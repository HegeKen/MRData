#!/usr/bin/env python3
"""分析 miui-updates-tracker（../mut）的 RSS xml，把 ROM 包落库并核查本地 JSON。

流程：
  1. 遍历 ../mut/rss/*.xml，从 <link> 取出 ROM 包文件名（卡刷包 .zip / 线刷包 .tgz）
  2. 先把 roms 表已收录的包名读进内存；库里没有的才走 common.getData + common.checkDatabase 落库
  3. 本地设备 JSON 里没有这个包的：MIUI 包追加到 NewROMs.txt 备用，非 MIUI（HyperOS 等）跳过

注意：common 内使用 public/MRData/... 相对路径，脚本启动时会切到项目根目录。
"""

import argparse
import glob
import os
import xml.etree.ElementTree as ET

import common

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(SCRIPTS_DIR)))
RSS_DIR = os.path.join(os.path.dirname(PROJECT_ROOT), "mut", "rss")
NEW_ROMS_PATH = os.path.join(PROJECT_ROOT, "public", "MRData", "scripts", "NewROMs.txt")


def load_packages():
	"""解析 RSS 目录下的 xml，返回去重后的 ROM 包文件名"""
	packages = {}
	for path in sorted(glob.glob(os.path.join(RSS_DIR, "*.xml"))):
		try:
			root = ET.parse(path).getroot()
		except Exception as exc:
			print(f"[解析失败] {os.path.basename(path)}: {type(exc).__name__}: {exc}")
			continue
		for item in root.iter("item"):
			link = (item.findtext("link") or "").strip()
			if not link:
				continue
			filename = link.rstrip("/").split("/")[-1]
			if not filename.endswith((".zip", ".tgz")):
				continue
			if "blockota" in filename or "miui-ota" in filename:
				continue
			packages.setdefault(filename, os.path.basename(path))
	return packages


def load_new_roms():
	if not os.path.exists(NEW_ROMS_PATH):
		return set()
	with open(NEW_ROMS_PATH, "r", encoding="utf-8") as f:
		return {line.strip() for line in f if line.strip()}


def local_filenames(device, cache):
	"""设备 JSON 里已收录的包文件名（按设备缓存）"""
	if device in cache:
		return cache[device]
	filenames = set()
	try:
		devdata = common.loadJson(device)
	except Exception:
		devdata = None
	if devdata:
		for branch in devdata.get("branches", []):
			for link in branch.get("links", []):
				for key in ("recovery", "fastboot"):
					if link.get(key):
						filenames.add(link[key])
	cache[device] = filenames
	return filenames


def append_new_rom(filename):
	with open(NEW_ROMS_PATH, "a", encoding="utf-8") as f:
		f.write(filename + "\n")


def load_rom_index():
	"""一次性把 roms 表里已收录的包名读进内存，避免逐包查库（也避免 checkDatabase 里的网络补录）"""
	from pymysql import Connection

	import config

	index = {}
	cnx = Connection(user=config.user, password=config.password, host=config.host,
	                 port=config.port, database=config.database, autocommit=True)
	try:
		cursor = cnx.cursor()
		cursor.execute("SELECT device, type, version, recovery, fastboot FROM roms")
		for device, rom_type, version, recovery, fastboot in cursor.fetchall():
			for filename in (recovery, fastboot):
				if filename:
					index[filename] = (device, rom_type, version)
	finally:
		cnx.close()
	return index


def main():
	parser = argparse.ArgumentParser(description="分析 mut 的 RSS xml，落库并核查本地 JSON")
	parser.add_argument("--limit", type=int, default=0, help="最多处理多少个新包（0 为不限制）")
	args = parser.parse_args()

	os.chdir(PROJECT_ROOT)
	packages = load_packages()
	new_roms = load_new_roms()
	index = load_rom_index()
	print(f"[MUTRSS] {len(packages)} 个 ROM 包待核查，库内已收录 {len(index)} 个包，NewROMs.txt 已有 {len(new_roms)} 条", flush=True)

	json_cache = {}
	checked = stored = queued = existed = skipped = failed = 0
	for filename in sorted(packages):
		if filename in new_roms:
			existed += 1
			continue
		if args.limit and checked >= args.limit:
			break
		checked += 1
		if checked % 200 == 0:
			print(f"[MUTRSS] 进度 {checked}：落库 {stored}，待补录 {queued}，跳过 {skipped}，失败 {failed}", flush=True)
		info = index.get(filename)
		if info:
			# 库里已有这条包，跳过查库与网络补录
			device, rom_type, version = info
		else:
			try:
				data = common.getData(filename)
			except Exception as exc:
				print(f"[跳过] 无法解析 {filename}: {type(exc).__name__}: {exc}", flush=True)
				failed += 1
				continue
			if not isinstance(data, tuple) or len(data) != 12:
				print(f"[跳过] 无法解析 {filename}", flush=True)
				failed += 1
				continue
			device, code, android, version, rom_type, bigver, region, tag, zone, branch, filetype, _ = data
			try:
				common.checkDatabase(device, code, android, version, rom_type, bigver, region, tag, zone, branch, filetype, filename)
			except Exception as exc:
				print(f"[落库失败] {filename}: {type(exc).__name__}: {exc}", flush=True)
				failed += 1
				continue
			stored += 1
			index[filename] = (device, rom_type, version)
		if device and filename in local_filenames(device, json_cache):
			continue
		if rom_type != "MIUI":
			skipped += 1
			continue
		append_new_rom(filename)
		new_roms.add(filename)
		queued += 1
		print(f"[待补录] {device or filename} {version}：{filename}", flush=True)

	print(f"[MUTRSS] 完成：核查 {checked}，落库 {stored}，写入 NewROMs {queued}，"
	      f"非 MIUI 跳过 {skipped}，已在 NewROMs {existed}，失败 {failed}", flush=True)


if __name__ == "__main__":
	main()
