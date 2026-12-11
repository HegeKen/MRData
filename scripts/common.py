import json
from sys import platform
import base64
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
import requests
from selenium import webdriver
from selenium.webdriver.edge.options import Options
from bs4 import BeautifulSoup
from datetime import datetime, timedelta, date, timezone
from requests.adapters import HTTPAdapter
from pymysql import Connection
import config
from requests.adapters import HTTPAdapter
import os
from typing import List, Tuple, Any, Optional
import re
import struct
import urllib
import urllib.parse
from urllib3.util.retry import Retry
from urllib.parse import quote

test = ['marble']
sdk = {
	'17': '37',
	'16': '36',
	'15': '35',
	'14': '34',
	'13': '33',
	'12': '31',
	'11': '30',
	'10': '29',
	'9': '28',
	'8.1': '27',
	'8': '26',
	'7.1': '25',
	'7': '24',
	'6': '23',
	'5.1': '22',
	'5': '21',
	'4.4': '19',
	'4.3': '18',
	'4.2': '17',
	'4.1': '16',
	'4': '14',
	'2.3.6': '9',
	'2.3.5': '9',
	'2.3': '9',
	'2': '9'
}

def android(ver):
	if ver == "16.0":
		return "W"
	if ver == "15.0":
		return "V"
	elif ver == "14.0":
		return "U"
	elif ver == "13.0":
		return "T"
	elif ver == "12.0":
		return "S"
	elif ver == "11.0":
		return "R"
	elif ver == "10.0":
		return "Q"
	elif ver == "9.0":
		return "P"
	elif ver == "8.1":
		return "O"
	elif ver == "8.0":
		return "O"
	elif ver == "7.1":
		return "N"
	elif ver == "7.0":
		return "N"
	elif ver == "6.0":
		return "M"
	elif ver == "5.1":
		return "L"
	elif ver == "5.0":
		return "L"
	elif ver == "4.4":
		return "K"
	elif ver == "4.3":
		return "J"
	elif ver == "4.2":
		return "J"
	elif ver == "4.1":
		return "J"
	elif ver == "4.0":
		return "I"
	else:
		return "U"
	 

branches = [
	{
		"code": "",
		"tag": "CNXM",
		"region": "cn",
		"carrier": ["","chinatelecom","chinamobile","chinaunicom"],
		"zone": "1"
	},
	{
		"code": "_demo",
		"tag": "CNDM",
		"region": "cn",
		"carrier": ["","chinatelecom","chinamobile","chinaunicom"],
		"zone": "1"
	},
	{
		"code": "_tw_global",
		"tag": "TWXM",
		"region": "tw",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "_global",
		"tag": "MIXM",
		"region": "global",
		"carrier": [],
		"zone": "2"
	},
		{
		"code": "_dc_global",
		"tag": "MIDC",
		"region": "global",
		"carrier": ["dc"],
		"zone": "2"
	},
	{
		"code": "_eea_global",
		"tag": "EUXM",
		"region": "eea",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "_eea_hg_global",
		"tag": "EUHG",
		"region": "eea",
		"carrier": [
			"h3g"
		],
		"zone": "2"
	},
	{
		"code": "_eea_or_global",
		"tag": "EUOR",
		"region": "eea",
		"carrier": [
			"orange"
		],
		"zone": "2"
	},
	{
		"code": "_eea_tf_global",
		"tag": "EUTF",
		"region": "eea",
		"carrier": [
			"tf"
		],
		"zone": "2"
	},
	{
		"code": "_eea_by_global",
		"tag": "EUBY",
		"region": "eea",
		"carrier": [
			"by"
		],
		"zone": "2"
	},
	{
		"code": "_eea_vf_global",
		"tag": "EUVF",
		"region": "eea",
		"carrier": [
			"vodafone"
		],
		"zone": "2"
	},
	{
		"code": "_eea_sf_global",
		"tag": "EUSF",
		"region": "eea",
		"carrier": [
			"sfr"
		],
		"zone": "2"
	},
	{
		"code": "_eea_ti_global",
		"tag": "EUTI",
		"region": "eea",
		"carrier": [
			"tim"
		],
		"zone": "2"
	},
	{
		"code": "_ru_global",
		"tag": "RUXM",
		"region": "ru",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "_id_global",
		"tag": "IDXM",
		"region": "id",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "_tr_global",
		"tag": "TRXM",
		"region": "tr",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "_cl_en_global",
		"tag": "CLEN",
		"region": "cl",
		"carrier": [
			"en"
		],
		"zone": "2"
	},
	{
		"code": "_lm_cr_global",
		"tag": "LMCR",
		"region": "lm",
		"carrier": [
			"cr"
		],
		"zone": "2"
	},
	{
		"code": "_mx_at_global",
		"tag": "MXAT",
		"region": "mx",
		"carrier": [
			"at"
		],
		"zone": "2"
	},
	{
		"code": "_in_global",
		"tag": "INXM",
		"region": "in",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "in_in_global",
		"tag": "INXM",
		"region": "in",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "_mx_tc_global",
		"tag": "MXTC",
		"region": "mx",
		"carrier": [
			"telcel"
		],
		"zone": "2"
	},
	{
		"code": "_in_rf_global",
		"tag": "INRF",
		"region": "in",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "n_tw_global",
		"tag": "TWXM",
		"region": "tw",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "n_global",
		"tag": "MIXM",
		"region": "global",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "n_eea_global",
		"tag": "EUXM",
		"region": "eea",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "n_eea_hg_global",
		"tag": "EUHG",
		"region": "eea",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "n_eea_or_global",
		"tag": "EUOR",
		"region": "eea",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "n_eea_tf_global",
		"tag": "EUTF",
		"region": "eea",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "n_eea_vf_global",
		"tag": "EUVF",
		"region": "eea",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "n_eea_sf_global",
		"tag": "EUSF",
		"region": "eea",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "n_eea_ti_global",
		"tag": "EUTI",
		"region": "eea",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "n_ru_global",
		"tag": "RUXM",
		"region": "ru",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "n_id_global",
		"tag": "IDXM",
		"region": "id",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "n_tr_global",
		"tag": "TRXM",
		"region": "tr",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "n_th_as_global",
		"tag": "THAS",
		"region": "th",
		"carrier": [
			"as"
		],
		"zone": "2"
	},
	{
		"code": "n_cl_en_global",
		"tag": "CLEN",
		"region": "global",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "n_lm_cr_global",
		"tag": "LMCR",
		"region": "global",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "n_mx_at_global",
		"tag": "MXAT",
		"region": "global",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "g_tw_global",
		"tag": "TWXM",
		"region": "tw",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "g_eea_global",
		"tag": "EUXM",
		"region": "eea",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "g_eea_or_global",
		"tag": "EUOR",
		"region": "eea",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "g_eea_tf_global",
		"tag": "EUTF",
		"region": "eea",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "g_eea_vf_global",
		"tag": "EUVF",
		"region": "eea",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "g_eea_sf_global",
		"tag": "EUSF",
		"region": "eea",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "g_eea_ti_global",
		"tag": "EUTI",
		"region": "eea",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "g_ru_global",
		"tag": "RUXM",
		"region": "ru",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "g_tr_global",
		"tag": "TRXM",
		"region": "tr",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "g_lm_cr_global",
		"tag": "LMCR",
		"region": "global",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "_eea_hg_global",
		"tag": "EUHG",
		"region": "eea",
		"carrier": ["h3g"],
		"zone": "2"
	},
	{
		"code": "_jp_global",
		"tag": "JPXM",
		"region": "jp",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "_za_mt_global",
		"tag": "ZAMT",
		"region": "za",
		"carrier": [
			"mt"
		],
		"zone": "2"
	},
	{
		"code": "_lm_ms_global",
		"tag": "LMMS",
		"region": "lm",
		"carrier": [
			"movistar"
		],
		"zone": "2"
	},
	{
		"code": "_gt_tg_global",
		"tag": "GTTG",
		"region": "gt",
		"carrier": [
			"gt"
		],
		"zone": "2"
	},
	{
		"code": "_za_vc_global",
		"tag": "ZAVC",
		"region": "za",
		"carrier": [
			"vc"
		],
		"zone": "2"
	},
	{
		"code": "_jp_sb_global",
		"tag": "JPSB",
		"region": "jp",
		"carrier": [
			"sb"
		],
		"zone": "2"
	},
	{
		"code": "_jp_kd_global",
		"tag": "JPKD",
		"region": "global",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "_kr_gu_global",
		"tag": "KRGU",
		"region": "global",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "_kr_kt_global",
		"tag": "KRKT",
		"region": "global",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "_kr_sk_global",
		"tag": "KRSK",
		"region": "global",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "_h3g_global",
		"tag": "MIHG",
		"region": "global",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "_in_fk_global",
		"tag": "INFK",
		"region": "in",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "_kr_global",
		"tag": "KRXM",
		"region": "global",
		"carrier": [],
		"zone": "2"
	},
	{
		"code": "_kr_global",
		"tag": "KRXM",
		"region": "kr",
		"carrier": [],
		"zone": "2"
	}
]

currentStable = ['klein', 'air', 'blue', 'water', 'fog', 'sapphire', 'sapphiren', 'emerald', 'gold', 'garnet', 'zircon', 'gale', 'aristotle',
								 'umi', 'cmi', 'monet', 'vangogh', 'cas', 'thyme', 'venus', 'courbet', 'star', 'renoir', 'agate', 'vili', 'lisa',
								 'pissarroin', 'cupid', 'zeus', 'psyche', 'daumier', 'mayfly', 'unicorn', 'thor', 'taoyao', 'plato',
								 'fuxi', 'nuwa', 'ishtar', 'cetus', 'odin', 'zizhan', 'babylon', 'nabu', 'elish', 'enuma', 'dagu', 'pipa',
								 'liuqin', 'yudi', 'mona', 'zijin', 'ziyi', 'yuechu', 'lancelot', 'dandelion', 'angelica', 'angelican',
								 'cattail', 'dandelion_c3l2', 'fire', 'earth', 'biloba', 'merlin', 'lime', 'cannon', 'gauguin', 'joyeuse',
								 'excalibur', 'curtana', 'mojito', 'curtana_in_rf', 'sweet', 'camellia', 'chopin', 'rosemary', 'lilac', 'selene',
								 'evergo', 'pissarro', 'spes', 'spesn', 'veux', 'fleur', 'viva', 'vida', 'light', 'lightcm', 'opal', 'xaga',
								 'sunstone', 'sky', 'ruby', 'redwood', 'marble', 'pearl', 'tapas', 'topaz', 'sweet_k6a', 'sea', 'cezanne',
								 'apollo', 'alioth', 'haydn', 'ares', 'munch', 'ingres', 'rubens', 'matisse', 'diting', 'mondrian', 'socrates',
								 'corot', 'rembrandt', 'yunluo', 'xun', 'ice', 'angelicain', 'frost', 'evergreen', 'rock',
								 'rosemary_p', 'surya', 'vayu', 'moonstone']
newDevices = ['air', 'gale', 'gust', 'freeguy', 'sapphiren', 'sapphire',
							'aristotle', 'garnet', 'zircon', 'gold']

onedevices = ["blue", "tissot", "jasmine",
							"laurel", "tiare", "ice", "water"]

cn_devices = ['babylon', 'cas', 'cetus', 'dagu', 'daumier', 'duchamp', 'elish', 'enuma', 'evergo', 'haydnin', 'lightcm',
							'liuqin', 'manet', 'matisse', 'mayfly', 'mona', 'odin', 'pearl', 'rembrandt', 'rubens', 'socrates', 'thor',
							'thyme', 'unicorn', 'yudi', 'yuechu', 'zijin', 'zizhan']
gb_devices = ['blue', 'agate', 'aristotle', 'biloba', 'courbet', 'curtana_in_rf', 'curtana', 'evergreen', 'fire', 'fleur', 'fog',
							'frost', 'ice', 'lilac', 'mojito', 'monet', 'moonstone', 'opal', 'pissarroin', 'plato', 'rock', 'rosemary_p',
							'rosemary', 'sapphire', 'sapphiren', 'sea', 'spes', 'spesn', 'sweet_k6a', 'sweet', 'taoyao', 'tapas', 'tiare',
							'topaz', 'vida', 'vili', 'viva', 'water',]
both_regions = ['alioth', 'ares', 'camellia', 'camellia', 'chopin', 'cmi', 'corot', 'cupid', 'dandelion_c3l2', 'dandelion',
							'diting', 'earth', 'fuxi', 'garnet', 'gauguin', 'gold', 'haydn', 'ingres', 'ishtar', 'light', 'lime',
							'lisa', 'marble', 'mondrian', 'munch', 'nabu', 'nuwa', 'pipa', 'pissarro', 'psyche', 'renoir', 'ruby',
							'selene', 'sky', 'star', 'sunstone', 'umi', 'venus', 'xaga', 'xun', 'yunluo', 'zeus', 'zircon', 'ziyi']

fullDevices = [
							 "agate", "air", "alioth", "andromeda", "angelica", "angelicain", "angelican", "apollo",
							 "aqua", "ares", "aries", "aristotle", "armani", "atom", "babylon", "begonia", "beryllium",
							 "biloba", "blue", "bomb", "cactus", "camellia", "camellian", "cancro_lte_ct", "cancro", "cannon",
							 "cappu", "capricorn", "cas", "cattail", "cepheus", "cereus", "cetus", "cezanne", "chiron", "chopin", "citrus", "clover",
							 "cmi", "corot", "courbet", "crux", "cupid", "curtana_in_rf", "curtana", "dagu", "daisy", "dandelion_c3l2", "dandelion", "daumier",
							 "davinci", "dior", "dipper", "diting", "earth", "elish", "emerald", "enuma", "equuleus", "evergo",
							 "evergreen", "excalibur", "ferrari", "fire", "fleur", "fog", "frost", "fuxi", "gale", "garnet", "gauguin",
							 "gemini", "ginkgo", "gold", "gram", "grus", "gucci", "haydn",
							 "helium", "hennessy", "hermes", "hydrogen", "ice", "ido_xhdpi",
							 "ingres", "ishtar", "jasmine", "jason", "joyeuse", "kate", "kenzo", "lancelot", "land", "latte",
							 "laurel_sprout", "laurus", "lavender", "lcsh92_wet_jb9", "lcsh92_wet_tdd", "lcsh92_wet_xm_td", "lcsh92",
							 "leo", "libra", "light", "lightcm", "lilac", "lime", "lisa", "lithium", "liuqin", "lmi", "lotus", "lte26007",
							 "marble", "markw", "matisse", "mayfly", "meri", "merlin", "mido", "mione_plus",
							 "mocha", "mojito", "mona", "mondrian", "monet", "moonstone", "munch", "nabu", "natrium",
							 "nikel", "nitrogen", "nuwa", "odin", "olive", "olivelite", "olivewood", "omega", "onc", "onclite", "opal", "oxygen", "pearl",
							 "perseus", "phoenix", "picasso_48m", "picasso", "pine", "pipa", "pisces", "pissarro", "pissarroin",
							 "platina", "plato", "polaris", "prada", "psyche", "pyxis", "raphael", "raphaels", "redwood",
							 "rembrandt", "renoir", "riva", "rock", "rolex", "rosemary_p", "rosemary", "rosy", "rubens", "ruby",
							 "sagit", "sakura", "santoni", "sapphire", "sapphiren", "scorpio", "sea", "selene", "shiva", "sirius",
							 "sky", "socrates", "spes", "spesn", "star", "sunstone", "surya", "sweet_k6a", "sweet", "taoyao", "tapas", "taurus", "thor",
							 "thyme", "tiare", "tiffany", "tissot", "toco", "topaz", "tucana", "tulip", "ugg", "ugglite", "umi", "unicorn", "ursa",
							 "vangogh", "vayu", "vela", "venus", "veux", "vida", "vili", "vince", "violet", "virgo_lte_ct", "virgo", "viva", "water","klein",
							 "wayne", "whyred", "willow", "wt86047_pro", "wt86047", "wt88047_pro", "wt88047", "wt93007", "wt93807", "wt96007", "wt98007",
							 "xaga", "xun", "ysl", "yudi", "yuechu", "yunluo", "zeus", "zijin", "zircon", "ziyi", "zizhan"
]
CurrentIDS = ['1903501', '1903480', '1903417', '1903390', '1903375', '1903315', '1903275', '1903295', '1903235', '1903215', '1903195', '1903175',
							'1903074', '1903073', '1903072', '1903071', '1903070', '1902963', '1903335', '1902961', '1902959', '1902958', '1900614', '1900739',
							'1900612', '1900611', '1900610', '1900609', '1900608', '1900607', '1900606', '1900604', '1900603', '1900602', '1900601', '1900600',
							'1900598', '1900597', '1900595', '1900594', '1900593', '1900596', '1900591', '1900590', '1900592', 
							'1900578', '1900579', '1900580', '1900581', '1900582', '1900583', '1900584', '1900585', '1900586', '1900587', '1900588', '1900589',
							'1900587', '1900586', '1900585', '1900584', '1900583', '1900582', '1900581', '1900580', '1900579', '1900578', '1900577', '1900576',
							'1900575', '1900574', '1900573', '1900571', '1900570', '1900567', '1900566', '1900565', '1900564', '1900563', '1900562', '1900561',
							'1900560', '1900559', '1900558', '1900557', '1900556', '1900555', '1900554', '1900553', '1900552', '1900551', '1900549', '1900547',
							'1900546', '1900545', '1900544', '1900543', '1900539', '1900538', '1900536', '1900535', '1900534', '1900533', '1900532', '1900531',
							'1900530', '1900529', '1900454', '1900453', '1900458', '1900457', '1900456', '1900455', '1900452', '1900450', '1900449', '1900448',
							'1900447', '1900446', '1900445', '1900440', '1900439', '1900438', '1900436', '1900435', '1900431', '1900430', '1900429', '1900428',
							'1900427', '1900425', '1900423', '1900440', '1900439', '1900438', '1900436', '1900435', '1900431', '1900430', '1900429', '1900428',
							'1900427', '1900425', '1900423', '1900422', '1900420', '1900419', '1900418', '1900415', '1900413', '1900412', '1900411', '1900410',
							'1900409', '1900408', '1900407', '1900406', '1900405', '1900404', '1900403', '1900401', '1900400', '1900399', '1900398', '1900397',
							'1900396', '1900395', '1900394', '1900393', '1900392', '1900391', '1900390', '1900389', '1900387', '1900386', '1900385', '1900383',
							'1900382', '1900381', '1900380', '1900379', '1900378', '1900377', '1900376', '1900375', '1900374', '1900372', '1900369', '1700360']
Full = ['1900587', '1900586', '1900585', '1900584', '1900583', '1900582', '1900581', '1900580', '1900579', '1900578', '1900577', '1900576',
				'1900575', '1900574', '1900573', '1900571', '1900570', '1900567', '1900566', '1900565', '1900564', '1900563', '1900562', '1900561',
				'1900560', '1900559', '1900558', '1900557', '1900556', '1900555', '1900554', '1900553', '1900552', '1900551', '1900549', '1900547',
				'1900546', '1900545', '1900544', '1900543', '1900539', '1900538', '1900536', '1900535', '1900534', '1900533', '1900532', '1900531',
				'1900530', '1900529', '1900528', '1900527', '1900526', '1900525', '1900458', '1900457', '1900456', '1900455', '1900454', '1900453',
				'1900452', '1900450', '1900449', '1900448', '1900447', '1900446', '1900445', '1900440', '1900439', '1900438', '1900436', '1900435',
				'1900431', '1900430', '1900429', '1900428', '1900427', '1900425', '1900423', '1900422', '1900420', '1900419', '1900418', '1900415',
				'1900413', '1900412', '1900411', '1900410', '1900409', '1900408', '1900407', '1900406', '1900405', '1900404', '1900403', '1900401',
				'1900400', '1900399', '1900398', '1900397', '1900396', '1900395', '1900394', '1900393', '1900392', '1900391', '1900390', '1900389',
				'1900387', '1900386', '1900385', '1900383', '1900382', '1900381', '1900380', '1900379', '1900378', '1900377', '1900376', '1900375',
				'1900374', '1900373', '1900372', '1900371', '1900370', '1900369', '1900367', '1900366', '1900365', '1900362', '1900361', '1900360',
				'1900357', '1900356', '1900355', '1900354', '1900353', '1900351', '1900346', '1900343', '1900342', '1900341', '1900340', '1900338',
				'1900336', '1900334', '1900333', '1900332', '1900328', '1900326', '1900323', '1900321', '1900320', '1900319', '1900318', '1900317',
				'1900316', '1900315', '1900314', '1900309', '1900303', '1900302', '1900301', '1900299', '1900298', '1900297', '1900274', '1900261',
				'1900240', '1900101', '1900082', '1900037', '1900001', '1800367', '1800366', '1800365', '1800362', '1800361', '1800360', '1800357',
				'1800356', '1800355', '1800354', '1800353', '1800351', '1800346', '1800343', '1800342', '1800341', '1800340', '1800338', '1800336',
				'1800334', '1800333', '1800332', '1800328', '1800326', '1800323', '1800321', '1800320', '1800319', '1800318', '1800317', '1800316',
				'1800315', '1800314', '1800309', '1800303', '1800302', '1800301', '1800299', '1800298', '1800297', '1800274', '1800261', '1800240',
				'1800101', '1800082', '1800037', '1800001', '1700367', '1700366', '1700365', '1700362', '1700361', '1700360', '1700357', '1700356',
				'1700355', '1700354', '1700353', '1700351', '1700349', '1700346', '1700345', '1700343', '1700342', '1700341', '1700340', '1700338',
				'1700336', '1700334', '1700333', '1700332', '1700328', '1700326', '1700323', '1700321', '1700320', '1700319', '1700318', '1700317',
				'1700316', '1700315', '1700314', '1700309', '1700303', '1700302', '1700301', '1700299', '1700298', '1700297', '1700274', '1700261',
				'1700240', '1700101', '1700082', '1700037', '1700002', '1700001']
flags = {
	'Mioneplus': 'mione_plus', 'MioneplusCDMA': 'mione_plus', 'NativeMioneplus': 'mione_plus', 'plus-ota-QDR68': 'mione_plus', 'plus-ota-QDR66': 'mione_plus', 'plus-ota-QDR65.zip': 'mione_plus', 'plus-ota-QDQ61.zip': 'mione_plus', 'plus-ota-QDO53.zip': 'mione_plus',
	'MI2': 'aries', 'MI2Beta': 'aries', 'MI2HK': 'aries', 'MI2TW': 'aries', 'NativeMI2': 'aries', 'MI2Global': 'aries',
	'MI2A': 'taurus', 'MI2ABeta': 'taurus', 'NativeMI2A': 'taurus',
	'MI3TD': 'pisces',
	"mist": "mist",
	"mist_demo": "mist",
	"iolite": "iolite",
	"SERENITYZAVCGlobal": "serenity",
	"serenity_za_vc_global": "serenity",
	"iolite_demo": "iolite",
	"guitar" : "guitar",
	"prague" : "prague",
	"prague_demo" : "prague",
	"yili" : "yili",
	"somalia_demo": "somalia",
	"arctic_eea_global": "arctic",
	"arctic_in_global": "arctic",
	"somalia": "somalia",
	"byron": "byron",
	"byron_demo": "byron",
	"arctic_lm_cr_global": "arctic",
	"guitar_global": "guitar",
	"guitar_tw_global": "guitar",
	"guitar_eea_global": "guitar",
	"guitar_ru_global": "guitar",
	"guitar_id_global": "guitar",
	"guitar_tr_global": "guitar",
	"arctic_dc_global": "arctic",
	"yili_demo" : "yili",
	'pipa_ep_stdee': 'pipa',
	"erhu": "erhu",
	"erhu_tw_global": "erhu",
	"erhu_global": "erhu",
	"erhu_ru_global": "erhu",
	"erhu_id_global": "erhu",
	"chagall_tw_global": "chagall",
	"chagall_global": "chagall",
	"chagall_dc_global": "chagall",
	"chagall_eea_global": "chagall",
	"chagall_ru_global": "chagall",
	"chagall_id_global": "chagall",
	"chagall_tr_global": "chagall",
	"chagall_in_global": "chagall",
	"chagall_lm_cr_global": "chagall",
	"warhol_tw_global": "warhol",
	"warhol_global": "warhol",
	"warhol_dc_global": "warhol",
	"warhol_eea_global": "warhol",
	"warhol_id_global": "warhol",
	"warhol_jp_global": "warhol",
	"warhol_lm_cr_global": "warhol",
	"warhol_ru_global": "warhol",
	'HOUJI': 'houji',
	'HOUJIDEMO': 'houji',
	'ALIOTHDEMO': 'alioth',
	"FLAREIDGlobal":"flare",
	"flare_id_global":"flare",
	"DUCHAMPIDGlobal": "duchamp",
	"duchamp_id_global": "duchamp",
	"sapphiren_tr_global": "sapphiren",
	"SAPPHIRENTRGlobal": "sapphiren",
	"vermeer_ep_stdee": "vermeer",
	"VERMEEREPSTDEE": "vermeer",
	"blue_ru_global": "blue",
	"BLUERUGlobal": "blue",
	"warhol_tr_global": "warhol",
	"pudding_eea_global": "pudding",
	"pudding_global": "pudding",
	"pudding_id_global": "pudding",
	"pudding_in_global": "pudding",
	"pudding_tw_global": "pudding",
	"pudding_ru_global": "pudding",
	"pudding_tr_global": "pudding",
	"pudding_dc_global":"pudding",
	"nezha_dc_global":"nezha",
	"pudding_lm_cr_global": "pudding",
	"nezha_lm_cr_global": "nezha",
	"nezha_id_global": "nezha",
	'WAYNE':'wayne',
	"nezha_global": "nezha",
	"nezha_tw_global": "nezha",
	"nezha_eea_global": "nezha",
	"nezha_in_global": "nezha",
	"nezha_ru_global": "nezha",
	"nezha_tr_global": "nezha",
	"SERENITYLMCRGlobal":"serenity",
	"serenity_lm_cr_global": "serenity",
	'AIRGlobal': 'air',
	'air_global': 'air',
	"goku_ep_stdee": "goku",
	"ruyi_ep_stdee": "ruyi",
	"GOKUEPSTDEE": "goku",
	"RUYIEPSTDEE": "ruyi",
	"blue_global": "blue",
	"blue_eea_global": "blue",
	"BLUEGlobal": "blue",
	"blue_in_global": "blue",
	"BLUEINGlobal": "blue",
	"blue_id_global": "blue",
	"BLUEIDGlobal": "blue",
	"amethyst_demo": "amethyst",
	"AMETHYSTDEMO": "amethyst",
	"amethyst": "amethyst",
	"AMETHYST": "amethyst",
	"dali_demo": "dali",
	"dali": "dali",
	"violin" : "violin",
	"SERENITYDCGlobal": "serenity",
	"serenity_dc_global": "serenity",
	"SERENITYEEASFGlobal": "serenity",
	"serenity_eea_sf_global": "serenity",
	"darwin_global" : "darwin",
	"charoite_mx_tc_global" : "charoite",
	"COROTJPSBGlobal" : "corot",
	"corot_jp_sb_global" : "corot",
	"creek_mx_tc_global" : "creek",
	"CUPIDMXTCGlobal" : "cupid",
	"dada_mx_tc_global" : "dada",
	"DEGASJPKDGlobal" : "degas",
	"degas_jp_kd_global" : "degas",
	"DEGASMXTCGlobal" : "degas",
	"degas_mx_tc_global" : "degas",
	"dew_mx_tc_global" : "dew",
	"DITINGJPSBGlobal" : "diting",
	"DITINGMXTCGlobal" : "diting",
	"EARTHMXTCGlobal" : "eatrh",
	"EMERALDMXTCGlobal" : "emerald",
	"emerald_mx_tc_global" : "emerald",
	"FIREMXTCGlobal" : "fire",
	"fire_mx_tc_global" : "fire",
	"GALEMXTCGlobal" : "gale",
	"gale_mx_tc_global" : "gale",
	"GARNETJPKDGlobal" : "garnet",
	"garnet_jp_kd_global" : "garnet",
	"GARNETMXTCGlobal" : "garnet",
	"garnet_mx_tc_global" : "garnet",
	"goya_mx_tc_global" : "goya",
	"klimt_mx_tc_global" : "klimt",
	"LAKEMXTCGlobal" : "lake",
	"lake_mx_tc_global" : "lake",
	"lapis_mx_tc_global" : "lapis",
	"MALACHITEMXTCGlobal" : "malachite",
	"malachite_mx_tc_global" : "malachite",
	"MOONMXTCGlobal" : "moon",
	"moon_mx_tc_global" : "moon",
	"nezha_mx_tc_global" : "nezha",
	"amethyst_mx_tc_global" : "amethyst",
	"AMETHYSTMXTCGlobal" : "amethyst",
	"ARISTOTLEJPKDGlobal" : "aristotle",
	"aristotle_jp_kd_global" : "aristotle",
	"ARISTOTLEMXTCGlobal" : "aristotle",
	"aristotle_mx_tc_global" : "aristotle",
	"obsidian_mx_tc_global": "obsidian",
	"emerald_mx_tc_global" : "emerald",
	"OPALMXTCGlobal" : "opal",
	"garnet_jp_kd_global" : "garnet",
	"obsidian_mx_tc_global" : "obsidian",
	"charoite_mx_tc_global" : "charoite",
	"dada_mx_tc_global" : "dada",
	"goya_mx_tc_global" : "goya",
	"creek_mx_tc_global" : "creek",
	"dew_mx_tc_global" : "dew",
	"klimt_mx_tc_global" : "klimt",
	"lapis_mx_tc_global" : "lapis",
	"nezha_mx_tc_global" : "nezha",
	"pudding_mx_tc_global" : "pudding",
	"ROTHKOJPSBGlobal" : "rothko",
	"ROTHKOMXTCGlobal" : "rothko",
	"rothko_mx_tc_global" : "rothko",
	"SAPPHIREMXTCGlobal" : "sapphire",
	"sapphire_mx_tc_global" : "sapphire",
	"SEAMXTCGlobal" : "sea",
	"sea_mx_tc_global" : "sea",
	"SERENITYMXTCGlobal" : "serenity",
	"SKYJPKDGlobal" : "sky",
	"sky_jp_kd_global" : "sky",
	"SKYJPSBGlobal" : "sky",
	"sky_jp_sb_global" : "sky",
	"spinel_mx_tc_global" : "spinel",
	"spring_jp_sb_global" : "spring",
	"TANZANITEMXTCGlobal" : "tanzanite",
	"tanzanite_mx_tc_global" : "tanzanite",
	"TAPASMXTCGlobal" : "tapas",
	"tapas_mx_tc_global" : "tapas",
	"OPALMXTCGlobal" : "opal",
	"pudding_mx_tc_global" : "pudding",
	"ROTHKOJPSBGlobal" : "rothko",
	"ROTHKOMXTCGlobal" : "rothko",
	"rothko_mx_tc_global" : "rothko",
	"SAPPHIREMXTCGlobal" : "sapphire",
	"sapphire_mx_tc_global" : "sapphire",
	"SEAMXTCGlobal" : "sea",
	"sea_mx_tc_global" : "sea",
	"SERENITYMXTCGlobal" : "serenity",
	"SKYJPKDGlobal" : "sky",
	"sky_jp_kd_global" : "sky",
	"SKYJPSBGlobal" : "sky",
	"sky_jp_sb_global" : "sky",
	"spinel_mx_tc_global" : "spinel",
	"spring_jp_sb_global" : "spring",
	"TANZANITEMXTCGlobal" : "tanzanite",
	"tanzanite_mx_tc_global" : "tanzanite",
	"TAPASMXTCGlobal" : "tapas",
	"tapas_mx_tc_global" : "tapas",
	"onyx_global": "onyx",
	"taiko_id_global": "taiko",
	"taiko_tr_global": "taiko",
	"taiko_demo":"taiko",
	"taiko":"taiko",
	"OBSIDIANMXTCGlobal" : "obsidian",
	"hongkong_dc_global": "hongkong",
	"hongkong_lm_cr_global": "hongkong",
	"hongkong_tr_global": "hongkong",
	"madrid_dc_global": "madrid",
	"madrid_ru_global": "madrid",
	"ZEUSMXTCGlobal" : "zeus",
	"rothko_jp_sb_global" : "rothko",
	"darwin_eea_global" : "darwin",
	"darwin_ru_global" : "darwin",
	"darwin_tr_global" : "darwin",
	"arctic_mx_tc_global" : "arctic",
	"hongkong_tw_global" : "hongkong",
	"hongkong_eea_global" : "hongkong",
	"hongkong_ru_global" : "hongkong",
	"madrid_tr_global" : "madrid",
	"madrid_lm_cr_global" : "madrid",
	"madrid_mx_tc_global" : "madrid",
	"madrid_global" : "madrid",
	"hongkong_global" : "hongkong",
	"venice" : "venice",
	"venice_demo" : "venice",
	"hongkong_id_global" : "hongkong",
	"hongkong_jp_global" : "hongkong",
	"madrid_tw_global" : "madrid",
	"madrid_eea_global" : "madrid",
	"madrid_id_global" : "madrid",
	"madrid_jp_global" : "madrid",
	"taiko_ru_global": "taiko",
	"koto_ru_global": "koto",
	"violin_demo" : "violin",
	"koto_in_global" : "koto",
	"turner_demo":"turner",
	"turner": "turner",
	"arctic_global": "arctic",
	"organ":"organ",
	"organ_ru_global": "organ",
	"organ_dc_global": "organ",
	"dew_mx_at_global": "dew",
	"tornado_in_global": "tornado",
	"onyx_tw_global": "onyx",
	"onyx_ru_global": "onyx",
	"onyx_id_global": "onyx",
	"beryl_demo": "beryl",
	"onyx_eea_global": "onyx",
	"onyx_in_global": "onyx",
	"bixi": "bixi",
	"bixi_demo": "bixi",
	"koto_dc_global": "koto",
	"flare_ru_global": "flare",
	"spark_ru_global": "spark",
	"FLARERUGlobal": "flare",
	"SPARKRUGlobal": "spark",
	'THORDEMO':'thor',
	'XAGADEMO':'xaga',
	"SERENITYGlobal": "serenity",
	"serenity_global": "serenity",
	'DITINGDEMO':'diting',
	'LAURELSPROUTMXTCGlobal':'laurel_sprout',
	"cupid_cl_en_global" : "cupid",
	"CUPIDCLENGlobal" : "cupid",
	"garnet_dc_global" : "garnet",
	"GARNETDCGlobal" : "garnet",
	"moon_cl_en_global" : "moon",
	"MOONLMCRGlobal" : "moon",
	"sky_lm_cr_global" : "sky",
	"SKYLMCRGlobal" : "sky",
	"lake_dc_global" : "lake",
	"LAKEDCGlobal" : "lake",
	"lake_id_global": "lake",
	"LAKEIDGlobal": "lake",
	"rothko_eea_global": "rothko",
	"ROTHKOEEAGlobal": "rothko",
	"rothko_global": "rothko",
	"rothko_ru_global": "rothko",
	"rothko_id_global": "rothko",
	"ROTHKOGlobal": "rothko",
	"ROTHKORUGlobal": "rothko",
	"ROTHKOIDGlobal": "rothko",
	"degas_lm_cr_global":"degas",
	"DEGASLMCRGlobal":"degas",
	"degas_mx_at_global":"degas",
	"moon_lm_cr_global" : "moon",
	"tapas_lm_ms_global" : "tapas",
	"zorn_demo" : "zorn",
	"zorn" : "zorn",
	"ZORN" : "zorn",
	"miro" : "miro",
	"MIRO" : "miro",
	"rodin" : "rodin",
	"RODIN" : "rodin",
	"warm_in_global":"warm",
	"WARMINGlobal":"warm",
	"beryl_in_global":"beryl",
	"BERYLINGlobal":"beryl",
	"malachite_in_global":"malachite",
	"MALACHITEINGlobal":"malachite",
	"lake_tr_global" : "lake",
	"LAKETRGlobal" : "lake",
	"dada_ep_stdee" : "dada",
	"flame_ep_stdee" : "flame",
	"FLAMEEPSTDEE" : "flame",
	"miro_demo" : "miro",
	"DEGASMXATGlobal":"degas",
	"rothko_lm_cr_global":"rothko",
	"ROTHKOLMCRGlobal":"rothko",
	"lake_lm_cr_global":"lake",
	"LAKELMCRGlobal":"lake",
	"lake_gt_tg_global":"lake",
	"LAKEGTTGGlobal":"lake",
	"lake_mx_at_global":"lake",
	"LAKEMXATGlobal":"lake",
	"air_lm_cr_global":"air",
	"AIRLMCRGlobal":"air",
	"air_dc_global":"air",
	"AIRDCGlobal":"air",
	"amethyst_in_global" : "amethyst",
	"AMETHYSTINGlobal" : "amethyst",
	"AMETHYSTEEAGlobal":"amethyst",
	"amethyst_eea_global": "amethyst",
	"AMETHYSTTWGlobal":"amethyst",
	"amethyst_tw_global":"amethyst",
	"AMETHYSTIDGlobal":"amethyst",
	"amethyst_id_global":"amethyst",
	"amethyst_ru_global":"amethyst",
	"AMETHYSTRUGlobal":"amethyst",
	"AMETHYSTGlobal":"amethyst",
	"amethyst_global":"amethyst",
	"AMETHYSTDCGlobal":"amethyst",
	"amethyst_dc_global":"amethyst",
	"aristotle_lm_cr_global":"aristotle",
	"ARISTOTLELMCRGlobal":"aristotle",
	"aristotle_dc_global":"aristotle",
	"ARISTOTLEDCGlobal":"aristotle",
	"aristotle_cl_en_global":"aristotle",
	"ARISTOTLECLENGlobal":"aristotle",
	"aristotle_mx_at_global":"aristotle",
	"ARISTOTLEMXATGlobal":"aristotle",
	"emerald_lm_cr_global":"emerald",
	"EMERALDLMCRGlobal":"emerald",
	"emerald_dc_global":"emerald",
	"EMERALDDCGlobal":"emerald",
	"emerald_mx_at_global":"emerald",
	"EMERALDMXATGlobal":"emerald",
	"fire_lm_cr_global":"fire",
	"FIRELMCRGlobal":"fire",
	"fire_dc_global":"fire",
	"FIREDCGlobal":"fire",
	"fire_za_vc_global":"fire",
	"FIREZAVCGlobal":"fire",
	"fire_za_mt_global":"fire",
	"FIREZAMTGlobal":"fire",
	"fire_mx_at_global":"fire",
	"FIREMXATGlobal":"fire",
	"fire_gt_tg_global":"fire",
	"FIREGTTGGlobal":"fire",
	"gale_lm_cr_global":"gale",
	"GALELMCRGlobal":"gale",
	"gale_dc_global":"gale",
	"GALEDCGlobal":"gale",
	"gale_mx_at_global":"gale",
	"GALEMXATGlobal":"gale",
	"gale_gt_tg_global":"gale",
	"GALEGTTGGlobal":"gale",
	"garnet_lm_cr_global":"garnet",
	"GARNETLMCRGlobal":"garnet",
	"gold_lm_cr_global":"gold",
	"GOLDLMCRGlobal":"gold",
	"gold_dc_global":"gold",
	"GOLDDCGlobal":"gold",
	"gold_gt_tg_global":"gold",
	"GOLDGTTGGlobal":"gold",
	"light_cl_en_global":"light",
	"LIGHTCLENGlobal":"light",
	"moon_mx_at_global":"moon",
	"MOONMXATGlobal":"moon",
	"moon_dc_global":"moon",
	"MOONDCGlobal":"moon",
	"moon_gt_tg_global":"moon",
	"MOONGTTGGlobal":"moon",
	"sapphire_lm_cr_global":"sapphire",
	"SAPPHIRELMCRGlobal":"sapphire",
	"sapphire_dc_global":"sapphire",
	"SAPPHIREDCGlobal":"sapphire",
	"sapphire_mx_at_global":"sapphire",
	"SAPPHIREMXATGlobal":"sapphire",
	"sapphiren_dc_global":"sapphiren",
	"SAPPHIRENDCGlobal":"sapphiren",
	"sea_lm_ms_global":"sea",
	"SEALMMSGlobal":"sea",
	"sea_dc_global":"sea",
	"SEADCGlobal":"sea",
	"sea_gt_tg_global":"sea",
	"SEAGTTGGlobal":"sea",
	"sea_cl_en_global":"sea",
	"SEACLENGlobal":"sea",
	"sea_mx_at_global":"sea",
	"SEAMXATGlobal":"sea",
	"sea_lm_cr_global":"sea",
	"SEALMCRGlobal":"sea",
	"sky_cl_en_global":"sky",
	"SKYCLENGlobal":"sky",
	"sky_dc_global":"sky",
	"SKYDCGlobal":"sky",
	"taoyao_lm_cr_global":"taoyao",
	"TAOYAOLMCRGlobal":"taoyao",
	"TAPASLMMSGlobal":"tapas",
	"tapas_gt_tg_global":"tapas",
	"TAPASGTTGGlobal":"tapas",
	"tapas_cl_en_global":"tapas",
	"TAPASCLENGlobal":"tapas",
	"tapas_mx_at_global":"tapas",
	"TAPASMXATGlobal":"tapas",
	"tapas_lm_cr_global":"tapas",
	"TAPASLMCRGlobal":"tapas",
	"topaz_za_mt_global":"topaz",
	"TOPAZZAMTGlobal":"topaz",
	"topaz_za_vc_global":"topaz",
	"TOPAZZAVCGlobal":"topaz",
	"zircon_lm_cr_global":"zircon",
	"ZIRCONLMCRGlobal":"zircon",
	"zircon_dc_global":"zircon",
	"ZIRCONDCGlobal":"zircon",
	"degas_global": "degas",
	"degas_eea_global": "degas",
	"DEGASGlobal": "degas",
	"tanzanite_tw_global": "tanzanite",
	"TANZANITETWGlobal": "tanzanite",
	"TANZANITERUGlobal":"tanzanite",
	"tanzanite_ru_global":"tanzanite",
	"OBSIDIANLMCRGlobal":"obsidian",
	"obsidian_lm_cr_global":"obsidian",
	"DEGASEEAGlobal": "degas",
	"degas_tw_global": "degas",
	"DEGASTWGlobal": "degas",
	"degas_id_global": "degas",
	"DEGASIDGlobal": "degas",
	"degas_tr_global": "degas",
	"DEGASTRGlobal": "degas",
	"malachite": "malachite",
	"malachite_demo": "malachite",
	"degas_ru_global": "degas",
	"DEGASRUGlobal": "degas",
	"rothko_tw_global": "rothko",
	"ROTHKOTWGlobal": "rothko",
	"MALACHITE": "malachite",
	"MALACHITEDEMO": "malachite",
	"lake_tw_global": "lake",
	"lake_eea_global": "lake",
	"LAKEEEAGlobal": "lake",
	"malachite_ep_stdee":"malachite",
	"MALACHITEEPSTDEE":"malachite",
	"xun_ep_cmcc": "xun",
	"XUNEPCMCC": "xun",
	'BLUELMCRGlobal': 'blue',
	"ruyi_eea_global": "ruyi",
	"RUYIEEAGlobal": "ruyi",
	"rothko_tr_global": "rothko",
	"DEGASDCGlobal": "degas",
	"ROTHKODCGlobal": "rothko",
	"degas_dc_global": "degas",
	"rothko_dc_global": "rothko",
	"ROTHKOTRGlobal": "rothko",
	"LAKETWGlobal": "lake",
	"beryl": "beryl",
	"BERYL": "beryl",
	"SPARKINGlobal": "spark",
	"spark_in_global": "spark",
	'RUANEEAGlobal': 'ruan',
	"lake_global": "lake",
	"LAKEGlobal": "lake",
	'HM6EEASFGlobal': 'cereus',
	'ARESDEMO': 'ares',
	'MATISSEDEMO': 'matisse',
	'SOCRATESDEMO': 'socrates',
	"peridot_ep_stdee": "peridot",
	"PERIDOTEPSTDEE": "peridot",
	"PERIDOTTWGlobal": "peridot",
	"peridot_tw_global": "peridot",
	"klein_demo": "klein",
	"garnet_ep_cjcc": "garnet",
	"GARNETEPCJCC": "garnet",
	"klein": "klein",
	"klein_in_global": "klein",
	"KLEININGlobal": "klein",
	"klein_ru_global": "klein",
	"flare_eea_global": "flare",
	"flare_global": "flare",
	"SPARKGlobal": "spark",
	"SPARKEEAGlobal": "spark",
	"FLAREGlobal": "flare",
	"FLAREEEAGlobal": "flare",
	"spark_global": "spark",
	"spark_tw_global": "spark",
	"SPARKTWGlobal": "spark",
	"flare_tw_global": "flare",
	"FLARETWGlobal": "flare",
	"spark_eea_global": "spark",
	"KLEINRUGlobal": "klein",
	'ODINDEMO': 'odin',
	"RUANEEAGlobal": "ruan",
	"ruan_eea_global": "ruan",
	"ruan_ru_global": "ruan",
	"RUANRUGlobal": "ruan",
	"RUYITWGlobal": "ruyi",
	"ruyi_tw_global": "ruyi",
	"aurora_ep_stdee": "aurora",
	"AURORAEPSTDEE": "aurora",
	"breeze_ep_stdee": "breeze",
	"BREEZEEPSTDEE": "breeze",
	'BLUEEEAGlobal': 'blue',
	"degas_demo": "degas",
	"rothko_demo": "rothko",
	"pond_global": "pond",
	"flame": "flame",
	"FLAME": "flame",
	"flame_demo": "flame",
	"FLAMEDEMO": "flame",
	"ruan_ep_stdee": "ruan",
	"RUANEPSTDEE": "ruan",
	"PONDGlobal": "pond",
	"tides_demo": "tides",
	"ruyi_global": "ruyi",
	"RUYIGlobal": "ruyi",
	'ZIZHANDEMO': 'zizhan',
	'MONADEMO': 'mona',
	"dizi_eea_global": "dizi",
	"DIZIEEAGlobal": "dizi",
	"MOONTRGlobal": "moon",
	"moon_tr_global": "moon",
	"SHENGPREDPPGlobal": "sheng",
	"ruyi_demo": "ruyi",
	"goku_demo": "goku",
	"RUYIDEMO": "ruyi",
	"GOKUDEMO": "goku",
	"breeze_in_global": "breeze",
	"BREEZEINGlobal": "breeze",
	"ruan_global": "ruan",
	"RUANGlobal": "ruan",
	"ROTHKODEMO": "rothko",
	"TIDESDEMO": "tides",
	"DUCHAMPGlobal": "duchamp",
	"DUCHAMPEEAGlobal": "duchamp",
	"chenfeng": "chenfeng",
	"dizi": "dizi",
	"moon_id_global": "moon",
	"MOONIDGlobal": "moon",
	"zircon_jp_global": "zircon",
	"ZIRCONJPGlobal": "zircon",
	"moon_eea_global": "moon",
	"MOONEEAGlobal": "moon",
	"moon_ru_global": "moon",
	"MOONRUGlobal": "moon",
	"klein_global": "klein",
	"KLEINGlobal": "klein",
	"air_tw_global": "air",
	"AIRTWGlobal": "air",
	"breeze_demo": "breeze",
	"moon_tw_global": "moon",
	"MOONTWGlobal": "moon",
	"dizi_tr_global": "dizi",
	"DIZITRGlobal": "dizi",
	"babylon_ep_stdee": "babylon",
	"BABYLONEPSTDEE": "babylon",
	"gold_demo": "gold",
	"GOLDDEMO": "gold",
	"chenfeng_in_global": "chenfeng",
	"CHENFENGINGlobal": "chenfeng",
	"dizi_global": "dizi",
	"DIZIGlobal": "dizi",
	"dizi_ru_global": "dizi",
	"DIZIRUGlobal": "dizi",
	"dizi_id_global": "dizi",
	"DIZIIDGlobal": "dizi",
	"MOONGlobal": "moon",
	"moon_global": "moon",
	"goku": "goku",
	"COROTPREDPP": "corot",
	"COROTPREDPPGlobal": "corot",
	"HOUJIPREDPP": "houji",
	"SHENGPREDPP": "sheng",
	"dizi_tw_global": "dizi",
	"DIZITWGlobal": "dizi",
	"HOUJIPREDPPGlobal": "sheng",
	"SHENNONGPREDPP": "shennong",
	"vermeer_global": "vermeer",
	"peridot_id_global": "peridot",
	"PERIDOTIDGlobal": "peridot",
	"VERMEERGlobal": "vermeer",
	"air_eea_global": "air",
	"AIREEAGlobal": "air",
	'XUNINGlobal': 'xun',
	'xun_in_global': 'xun',
	"aurora_global": "aurora",
	"AURORAGlobal": "aurora",
	"peridot": "peridot",
	"ruan": "ruan",
	"vermeer_tw_global": "vermeer",
	"VERMEERTWGlobal": "vermeer",
	"SHENGIDGlobal": "sheng",
	"sheng_id_global": "sheng",
	"breeze": "breeze",
	"degas": "degas",
	"rothko": "rothko",
	"tides": "tides",
	"moon": "moon",
	"peridot_in_global": "peridot",
	"PERIDOTINGlobal": "peridot",
	"peridot_global": "peridot",
	"PERIDOTGlobal": "peridot",
	"peridot_eea_global": "peridot",
	"PERIDOTEEAGlobal": "peridot",
	"peridot_ru_global": "peridot",
	"PERIDOTRUGlobal": "peridot",
	"vermeer_eea_global": "vermeer",
	"VERMEEREEAGlobal": "vermeer",
	"SHENGGlobal": "sheng",
	"sheng_global": "sheng",
	"SHENGRUGlobal": "sheng",
	"sheng_ru_global": "sheng",
	"BREEZE": "breeze",
	"DEGAS": "degas",
	"ROTHKO": "rothko",
	"TIDES": "tides",
	"MOON": "moon",
	"dizi_demo": "dizi",
	"DIZIDEMO": "dizi",
	"ruan_demo": "ruan",
	"RUANDEMO": "ruan",
	"peridot_demo": "peridot",
	"PERIDOTDEMO": "peridot",
	"aurora_ru_global": "aurora",
	"AURORARUGlobal": "aurora",
	"dagu_ep_stdee": "dagu",
	"DAGUEPSTDEE": "dagu",
	"sheng_ep_stdee": "sheng",
	"SHENGEPSTDEE": "sheng",
	"AURORAINGlobal": "aurora",
	"aurora_in_global": "aurora",
	"aurora_tr_global": "aurora",
	"AURORATRGlobal": "aurora",
	"sheng_eea_global": "sheng",
	"SHENGEEAGlobal": "sheng",
	"manet_ep_stdee": "manet",
	"MANETEPSTDEE": "manet",
	"CHENFENG": "chenfeng",
	"DIZI": "dizi",
	"GOKU": "goku",
	"PERIDOT": "peridot",
	"aurora_eea_global": "aurora",
	"AURORAEEAGlobal": "aurora",
	"RUAN": "ruan",
	'OLIVELITELMCRGlobal': 'olivelite',
	'ONCLITELMCRGlobal': 'onclite',
	'PINEEEAORGlobal': 'pine',
	'PINEEEATFGlobal': 'pine',
	'PINEEEAVFGlobal': 'pine',
	'PINEEEASFGlobal': 'pine',
	'PYXISEEATFGlobal': 'pyxis',
	'PYXISEEAVFGlobal': 'pyxis',
	'PYXISEEASFGlobal': 'pyxis',
	'TUCANAEEAHGGlobal': 'tucana',
	'TUCANAEEAORGlobal': 'tucana',
	'TUCANAEEATFGlobal': 'tucana',
	'TUCANAEEAVFGlobal': 'tucana',
	'TUCANAEEATIGlobal': 'tucana',
	'WILLOWEEAHGGlobal': 'willow',
	'WILLOWEEAORGlobal': 'willow',
	'WILLOWEEATFGlobal': 'willow',
	'WILLOWEEAVFGlobal': 'willow',
	'WILLOWEEATIGlobal': 'willow',
	"duchamp_eea_global": "duchamp",
	"DUCHAMPRUGlobal": "duchamp",
	"duchamp_ru_global": "duchamp",
	"DUCHAMPINGlobal": "duchamp",
	"emerald_tr_global": "emerald",
	"EMERALDTRGlobal": "emerald",
	"garnet_ru_global": "garnet",
	"GARNETRUGlobal": "garnet",
	"blue_ru_global": "blue",
	"duchamp_ep_stdee": "duchamp",
	"DUCHAMPEPSTDEE": "duchamp",
	"houji_ru_global": "houji",
	"HOUJIRUGlobal": "houji",
	"BLUERUGlobal": "blue",
	"aurora_tw_global": "aurora",
	"AURORATWGlobal": "aurora",
	"blue_global": "blue",
	"BLUEGlobal": "blue",
	"blue_id_global": "blue",
	"BLUEIDGlobal": "blue",
	"AURORA": "aurora",
	"ruyi": "ruyi",
	"RUYI": "ruyi",
	"air_ep_stdee": "air",
	"AIREPSTDEE": "air",
	"sheng": "sheng",
	"SHENG": "sheng",
	"duchamp_in_global": "duchamp",
	"houji_ep_stdee": "houji",
	"HOUJIEPSTDEE": "houji",
	"shennong_ep_stdee": "shennong",
	"SHENNONGEPSTDEE": "shennong",
	'houji': 'houji',
	'emerald_eea_global': 'emerald',
	'EMERALDEEAGlobal': 'emerald',
	'emerald_ru_global': 'emerald',
	"houji_global": "houji",
	"klee": "klee",
	'PLATINAGlobal':'platina',
	"dash": "dash",
	"klee_demo": "klee",
	"dash_demo": "dash",
	"flute": "flute",
	"flute_demo": "flute",
	"flourite_in_global": "flourite",
	"myron_id_global": "myron",
	"HOUJIGlobal": "houji",
	"houji_in_global": "houji",
	"HOUJIINGlobal": "houji",
	"houji_id_global": "houji",
	"HOUJIIDGlobal": "houji",
	"houji_tw_global": "houji",
	"HOUJITWGlobal": "houji",
	"houji_tr_global": "houji",
	"HOUJITRGlobal": "houji",
	"sheng_demo": "sheng",
	"SHENGDEMO": "sheng",
	'sapphiren_eea_global': 'sapphiren',
	'SAPPHIRENEEAGlobal': 'sapphiren',
	'sapphiren_ru_global': 'sapphiren',
	'SAPPHIRENRUGlobal': 'sapphiren',
	'sapphiren_global': 'sapphiren',
	'SAPPHIRENGlobal': 'sapphiren',
	'sapphiren_tw_global': 'sapphiren',
	'SAPPHIRENTWGlobal': 'sapphiren',
	"aurora_demo": "aurora",
	"shennong_t": "shennong_t",
	"SHENNONGT": "shennong_t",
	"AURORADEMO": "aurora",
	"houji_eea_global": "houji",
	"HOUJIEEAGlobal": "houji",
	"corot_jp_global": "corot",
	"COROTJPGlobal": "corot",
	"yuechu_demo": "yuechu",
	"YUECHUDEMO": "yuechu",
	'sapphire_global': 'sapphire',
	'SAPPHIREGlobal': 'sapphire',
	'EMERALDRUGlobal': 'emerald',
	'zircon_tw_global': 'zircon',
	'ZIRCONTWGlobal': 'zircon',
	'VERMEER': 'vermeer',
	'duchamp_global': 'duchamp',
	'DUCHAMPTWGlobal': 'duchamp',
	'duchamp_tw_global': 'duchamp',
	'zircon_ep_stdee': 'zircon',
	'ZIRCONEPSTDEE': 'zircon',
	"blue_lm_cr_global": "blue",
	'VERMEERDEMO': 'vermeer',
	'vermeer_demo': 'vermeer',
	'water_eea_vf_global': 'water',
	'WATEREEAVFGlobal': 'water',
	'zircon_ru_global': 'zircon',
	'ZIRCONRUGlobal': 'zircon',
	'gale_eea_global': 'gale',
	'GALEEEAGlobal': 'gale',
	'gale_in_global': 'gale',
	'gale_tr_global': 'gale',
	'gold_tw_global': 'gold',
	'emerald_global': 'emerald',
	'EMERALDGlobal': 'emerald',
	'emerald_id_global': 'emerald',
	'EMERALDIDGlobal': 'emerald',
	'GOLDTWGlobal': 'gold',
	'GALETRGlobal': 'gale',
	'GALEINGlobal': 'gale',
	'xun_ep_stdee': 'xun',
	'XUNEPSTDEE': 'xun',
	'vermeer': 'vermeer',
	'DUCHAMP': 'duchamp',
	'DUCHAMPDEMO': 'duchamp',
	'garnet_tw_global': 'garnet',
	'GARNETTWGlobal': 'garnet',
	'duchamp_demo': 'duchamp',
	'sapphire_global': 'sapphire',
	'SAPPHIREGlobal': 'sapphire',
	'duchamp': 'duchamp',
	"somalia_in_global": "somalia",
	"arctic_id_global": "arctic",
	"dash_global": "dash",
	"dash_eea_global": "dash",
	"dash_ru_global": "dash",
	"dash_tw_global": "dash",
	"dash_in_global": "dash",
	"dash_id_global": "dash",
	"dash_tr_global": "dash",
	"klee_tw_global": "klee",
	"klee_global": "klee",
	"klee_eea_global": "klee",
	"klee_ru_global": "klee",
	"klee_id_global": "klee",
	"klee_tr_global": "klee",
	"klee_in_global": "klee",
	'gale_ru_global': 'gale',
	'GALERUGlobal': 'gale',
	'gold_global': 'gold',
	'gold_eea_global': 'gold',
	'gold_in_global': 'gold',
	'gold_id_global': 'gold',
	'gold_tr_global': 'gold',
	'GOLDGlobal': 'gold',
	'GOLDEEAGlobal': 'gold',
	'GOLDINGlobal': 'gold',
	'GOLDIDGlobal': 'gold',
	'GOLDTRGlobal': 'gold',
	"ruan_in_global": "ruan",
	"RUANINGlobal": "ruan",
	'garnet_global': 'garnet',
	'garnet_eea_global': 'garnet',
	'garnet_in_global': 'garnet',
	'garnet_id_global': 'garnet',
	'garnet_tr_global': 'garnet',
	'GARNETGlobal': 'garnet',
	'GARNETEEAGlobal': 'garnet',
	'GARNETINGlobal': 'garnet',
	'GARNETIDGlobal': 'garnet',
	'GARNETTRGlobal': 'garnet',
	'zircon_global': 'zircon',
	'zircon_eea_global': 'zircon',
	'zircon_in_global': 'zircon',
	'zircon_id_global': 'zircon',
	'zircon_tr_global': 'zircon',
	'ZIRCONGlobal': 'zircon',
	'ZIRCONEEAGlobal': 'zircon',
	'ZIRCONINGlobal': 'zircon',
	'ZIRCONIDGlobal': 'zircon',
	'ZIRCONTRGlobal': 'zircon',
	'GALEIDGlobal': 'gale',
	'gale_id_global': 'gale',
	'MANET': 'manet',
	'AIR': 'air',
	'air': 'air',
	'MANETDEMO': 'manet',
	'manet_demo': 'manet',
	'air_in_global': 'air',
	'AIRINGlobal': 'air',
	'fuxi_ep_sdlybjcg': 'fuxi',
	'FUXIEPSDLYBJCG': 'fuxi',
	'GALETWGlobal': 'gale',
	'gale_tw_global': 'gale',
	'manet': 'manet',
	'houji_demo': 'houji',
	'gale_global': 'gale',
	'GOLDEPSTDEE': 'gold',
	'gold_ep_stdee': 'gold',
	'pearl_ep_stdee': 'pearl',
	'PEARLEPSTDEE': 'pearl',
	'xaga_ep_stdee': 'xaga',
	'XAGAEPSTDEE': 'xaga',
	"corot_pre_dpp": "corot",
	"corot_pre_dpp_global": "corot",
	"houji_pre_dpp": "houji",
	"houji_pre_dpp_global": "houji",
	"sheng_pre_dpp": "sheng",
	"sheng_pre_dpp_global": "sheng",
	"shennong_pre_dpp": "shennong",
	"VERMEERRUGlobal": "vermeer",
	"vermeer_ru_global": "vermeer",
	'garnet_ep_stdee': 'garnet',
	'GARNETEPSTDEE': 'garnet',
	'GALEGlobal': 'gale',
	'shennong_demo': 'shennong',
	'SHENNONG': 'shennong',
	'SHENNONGDEMO': 'shennong',
	'shennong': 'shennong',
	'sapphire': 'sapphire',
	'SKYJPGlobal': 'sky',
	'sky_jp_global': 'sky',
	'SAPPHIRE': 'sapphire',
	'sapphiren': 'sapphiren',
	'SAPPHIREN': 'sapphiren',
	'PIPAEPSTDEE': 'pipa',
	'WATEREEASFGlobal': 'water',
	'WATERZAMTGlobal': 'water',
	'ANDROMEDAEEAVFGlobal': 'andromeda',
	'BEGONIALMCRGlobal': 'begonia',
	'OLIVEEEAHGGlobal': 'olive',
	'GRUSEEAORGlobal': 'grus',
	'CEPHEUSEEAORGlobal': 'cepheus',
	'CEPHEUSEEAVFGlobal': 'cepheus',
	'CEPHEUSEEAHGGlobal': 'cepheus',
	'XUN': 'xun',
	'aristotle_ru_global': 'aristotle',
	'ARISTOTLERUGlobal': 'aristotle',
	'MI3W': 'cancro',
	'AGATELMCRGlobal': 'agate',
	'ANGELICALMCRGlobal': 'angelica',
	'APOLLOEEAHGGlobal': 'apollo',
	'APOLLOEEAORGlobal': 'apollo',
	'APOLLOEEATFGlobal': 'apollo',
	'APOLLOEEAVFGlobal': 'apollo',
	'APOLLOEEASFGlobal': 'apollo',
	'APOLLOEEATIGlobal': 'apollo',
	'APOLLOMXTCGlobal': 'apollo',
	'APOLLOLMCRGlobal': 'apollo',
	'CAMELLIANEEATFGlobal': 'camellia',
	'CAMELLIANEEAHGGlobal': 'camellia',
	'CAMELLIANEEAORGlobal': 'camellia',
	'CAMELLIANEEAVFGlobal': 'camellia',
	'CAMELLIANEEASFGlobal': 'camellia',
	'CAMELLIANEEATIGlobal': 'camellia',
	'CANNONGEEAORGlobal': 'cannon',
	'CANNONGEEATFGlobal': 'cannon',
	'CANNONGEEAVFGlobal': 'cannon',
	'CANNONGEEASFGlobal': 'cannon',
	'CANNONGEEATIGlobal': 'cannon',
	'CANNONGLMCRGlobal': 'cannon',
	'DANDELIONC3L2EEABYGlobal': 'dandelion_c3l2',
	'DANDELIONC3L2EEASFGlobal': 'dandelion_c3l2',
	'EARTHEEAHGGlobal': 'earth',
	'EARTHEEAORGlobal': 'earth',
	'EARTHEEATFGlobal': 'earth',
	'EARTHEEABYGlobal': 'earth',
	'EARTHEEAVFGlobal': 'earth',
	'EARTHEEASFGlobal': 'earth',
	'EARTHEEATIGlobal': 'earth',
	'EARTHLMMSGlobal': 'earth',
	'EARTHMXATGlobal': 'earth',
	'EARTHGTTGGlobal': 'earth',
	"spring_eea_global": "spring",
	"spring_global": "spring",
	'EARTHZAMTGlobal': 'earth',
	'EARTHZAVCGlobal': 'earth',
	'FLEUREEAORGlobal': 'fleur',
	'FLEUREEABYGlobal': 'fleur',
	'FLEUREEASFGlobal': 'fleur',
	'FOGEEAHGGlobal': 'fog',
	'FOGEEAORGlobal': 'fog',
	'FOGEEATFGlobal': 'fog',
	'FOGEEAVFGlobal': 'fog',
	'FOGEEASFGlobal': 'fog',
	'FOGEEATIGlobal': 'fog',
	'GARNETDEMO': 'garnet',
	'GAUGUINEEAHGGlobal': 'gauguin',
	'GAUGUINEEAORGlobal': 'gauguin',
	'GAUGUINEEATFGlobal': 'gauguin',
	'GAUGUINEEAVFGlobal': 'gauguin',
	'GAUGUINEEASFGlobal': 'gauguin',
	'GAUGUINEEATIGlobal': 'gauguin',
	'HAYDNEEAHGGlobal': 'haydn',
	'HAYDNEEAORGlobal': 'haydn',
	'HAYDNEEATFGlobal': 'haydn',
	'HAYDNEEABYGlobal': 'haydn',
	'HAYDNEEAVFGlobal': 'haydn',
	'HAYDNEEASFGlobal': 'haydn',
	'HAYDNEEATIGlobal': 'haydn',
	'ICEMXTCGlobal': 'ice',
	'ICELMCRGlobal': 'ice',
	'ICEZAMTGlobal': 'ice',
	'ICEZAVCGlobal': 'ice',
	'ISHTAREPSTDEE': 'ishtar',
	'JOYEUSEEEAORGlobal': 'joyeuse',
	'JOYEUSEEEATFGlobal': 'joyeuse',
	'JOYEUSEEEAVFGlobal': 'joyeuse',
	'JOYEUSEEEASFGlobal': 'joyeuse',
	'JOYEUSELMCRGlobal': 'joyeuse',
	'LANCELOTEEASFGlobal': 'lancelot',
	'LIGHTEEAHGGlobal': 'light',
	'LIGHTEEAORGlobal': 'light',
	'LIGHTEEATFGlobal': 'light',
	'LIGHTEEABYGlobal': 'light',
	'LIGHTEEAVFGlobal': 'light',
	'LIGHTEEASFGlobal': 'light',
	'LIGHTEEATIGlobal': 'light',
	'LILACJPSBGlobal': 'lilac',
	'LIMEDEMO': 'lime',
	'LIMEYUNKE': 'lime',
	'LIMETL': 'lime',
	'LIMEEEAHGGlobal': 'lime',
	'LIMEEEAORGlobal': 'lime',
	'LIMEEEATFGlobal': 'lime',
	'LIMEEEAVFGlobal': 'lime',
	'LIMEEEASFGlobal': 'lime',
	'LIMEEEATIGlobal': 'lime',
	'LISALMCRGlobal': 'lisa',
	'LIUQINDEMO': 'liuqin',
	'LIUQINEPSTDEE': 'liuqin',
	'MARBLEEPSTDEE': 'marble',
	'MONDRIANDEMO': 'mondrian',
	'NUWADEMO': 'nuwa',
	'OPALEEAHGGlobal': 'opal',
	'OPALEEAORGlobal': 'opal',
	'OPALEEATFGlobal': 'opal',
	'OPALEEABYGlobal': 'opal',
	'OPALEEAVFGlobal': 'opal',
	'OPALEEASFGlobal': 'opal',
	'PIPADEMO': 'pipa',
	'PISSARRODEMO': 'pissarro',
	'ROSEMARYEEAORGlobal': 'rosemary',
	'ROSEMARYEEATFGlobal': 'rosemary',
	'ROSEMARYEEAVFGlobal': 'rosemary',
	'ROSEMARYEEASFGlobal': 'rosemary',
	'RUBYDEMO': 'ruby',
	'RUBYCLENGlobal': 'ruby',
	'RUBYLMCRGlobal': 'ruby',
	'RUBYMXATGlobal': 'ruby',
	'RUBYLMMSGlobal': 'ruby',
	'SELENEZAVCGlobal': 'selene',
	'SELENEZAMTGlobal': 'selene',
	'SKYEPSTDEE': 'sky',
	"rodin_id_global":"rodin",
	"xuanyuan":"xuanyuan",
	"muyu_id_global":"muyu",
	"muyu_ru_global":"muyu",
	"muyu_tr_global":"muyu",
	"muyu_tw_global":"muyu",
	"muyu_eea_global":"muyu",
	"muyu_global":"muyu",
	"uke_id_global":"uke",
	"uke_ru_global":"uke",
	"uke_tw_global":"uke",
	"uke_eea_global":"uke",
	"uke_global":"uke",
	"xuanyuan_tw_global":"xuanyuan",
	"xuanyuan_global":"xuanyuan",
	"xuanyuan_dc_global":"xuanyuan",
	"xuanyuan_eea_global":"xuanyuan",
	"xuanyuan_ru_global":"xuanyuan",
	"xuanyuan_id_global":"xuanyuan",
	"xuanyuan_tr_global":"xuanyuan",
	 "dada_tw_global":"dada",
	"dada_global":"dada",
	"dada_dc_global":"dada",
	"dada_eea_global":"dada",
	"dada_ru_global":"dada",
	"dada_in_global":"dada",
	"dada_id_global":"dada",
	"dada_lm_cr_global":"dada",
	"uke_tr_global":"uke",
	"MALACHITEMXATGlobal":"malachite",
	"malachite_lm_cr_global":"malachite",
	"malachite_mx_at_global":"malachite",
	"MALACHITELMCRGlobal":"malachite",
	"xuanyuan_demo":"xuanyuan",
	'SPESNEEAHGGlobal': 'spesn',
	'SPESNEEAORGlobal': 'spesn',
	'SPESNEEATFGlobal': 'spesn',
	'SPESNEEABYGlobal': 'spesn',
	'SPESNEEAVFGlobal': 'spesn',
	'SPESNEEASFGlobal': 'spesn',
	'SPESNEEATIGlobal': 'spesn',
	'SWEETEEAHGGlobal': 'sweet',
	'SWEETEEAORGlobal': 'sweet',
	'SWEETEEATFGlobal': 'sweet',
	'SWEETEEAVFGlobal': 'sweet',
	'SWEETEEASFGlobal': 'sweet',
	'SWEETEEATIGlobal': 'sweet',
	'VEUXEEAHGGlobal': 'veux',
	'VEUXEEAORGlobal': 'veux',
	'VEUXEEATFGlobal': 'veux',
	'VEUXEEABYGlobal': 'veux',
	'VEUXEEAVFGlobal': 'veux',
	'VEUXEEASFGlobal': 'veux',
	'VEUXEEATIGlobal': 'veux',
	'VILILMCRGlobal': 'vili',
	'WATEREEAHGGlobal': 'water',
	'WATEREEABYGlobal': 'water',
	'WATERCLENGlobal': 'water',
	'WATERMXTCGlobal': 'water',
	'WATERMXATGlobal': 'water',
	'WATERLMCRGlobal': 'water',
	'WATERZAVCGlobal': 'water',
	'YUNLUODEMO': 'yunluo',
	'ZIRCONDEMO': 'zircon',
	"DIZIINGlobal": "dizi",
	"dizi_in_global": "dizi",
	'Mione': 'mione_plus',
	'MI3': 'pisces',
	'UGG': 'ugg',
	'HM2WSG': 'wt98007',
	'umi': 'umi',
	'umi_pre': 'umi',
	'umi_global': 'umi',
	'umi_eea_global': 'umi',
	'umi_eea_hg_global': 'umi',
	'umi_eea_or_global': 'umi',
	'umi_eea_tf_global': 'umi',
	'umi_eea_vf_global': 'umi',
	'umi_eea_sf_global': 'umi',
	'umi_eea_ti_global': 'umi',
	'umi_ru_global': 'umi',
	'umi_in_global': 'umi',
	'umi_id_global': 'umi',
	'umi_tr_global': 'umi',
	'cmi': 'cmi',
	'cmi_pre': 'cmi',
	'cmi_global': 'cmi',
	'cmi_eea_global': 'cmi',
	'vangogh_pre': 'vangogh',
	'cas_pre': 'cas',
	'cas': 'cas',
	'thyme_pre': 'thyme',
	'star_pre': 'star',
	'renoir_pre': 'renoir',
	'lisa_pre': 'lisa',
	'psyche_pre': 'psyche',
	'plato_pre_dpp_global': 'plato',
	'fuxi_pre_gpp_global': 'fuxi',
	'fuxi_pre_dpp': 'fuxi',
	'fuxi_pre_dpp_global': 'fuxi',
	'nuwa_pre_gpp_global': 'nuwa',
	'nuwa_pre_dpp': 'nuwa',
	'nuwa_pre_dpp_global': 'nuwa',
	'cetus_pre': 'cetus',
	'odin_pre': 'odin',
	'nabu_pre': 'nabu',
	'elish_pre': 'elish',
	'enuma_pre': 'enuma',
	'pipa_pre_dpp': 'pipa',
	'mona_pre': 'mona',
	'lime_pre': 'lime',
	'cannon_pre': 'cannon',
	'gauguin_pre': 'gauguin',
	'camellia_pre': 'camellia',
	'chopin_pre': 'chopin',
	'chopin_id_global': 'chopin',
	'selenes': 'selene',
	'selene_ep_tly': 'selene',
	'evergo_pre': 'evergo',
	'pissarro_pre': 'pissarro',
	'xaga_demo': 'xaga',
	'sea_tw_global': 'sea',
	'sea_global': 'sea',
	'sea_eea_global': 'sea',
	'sea_ru_global': 'sea',
	'sea_tr_global': 'sea',
	'cezanne': 'cezanne',
	'cezanne_pre': 'cezanne',
	'alioth_pre': 'alioth',
	'haydn_pre': 'haydn',
	'ares_pre': 'ares',
	'ares_demo': 'ares',
	'ARISTOTLETWGlobal': 'aristotle',
	'ARISTOTLEGlobal': 'aristotle',
	'ARISTOTLEEEAGlobal': 'aristotle',
	'ARISTOTLEIDGlobal': 'aristotle',
	'ARISTOTLETRGlobal': 'aristotle',
	'COROTTWGlobal': 'corot',
	'XUNRUGlobal': 'xun',
	'XUNTRGlobal': 'xun',
	'COROTGlobal': 'corot',
	'COROTEEAGlobal': 'corot',
	'COROTRUGlobal': 'corot',
	'COROTTRGlobal': 'corot',
	'FUXIDEMO': 'fuxi',
	'REMBRANDTEPSTDEE': 'rembrandt',
	'FIREIDGlobal': 'fire',
	'MI3WMI4W': 'cancro', 'MI3WHK': 'cancro', 'MI3WTW': 'cancro', 'MI3WMY': 'cancro', 'MI3WSG': 'cancro', 'MI3WMI4WGlobal': 'cancro', 'MI3WGlobal': 'cancro',
	'MI4LTECT': 'cancro_lte_ct',
	'MI4i': 'ferrari', 'MI4iGlobal': 'ferrari', 'FERRARIGlobal': 'ferrari',
	'MI4c': 'libra', 'LIBRA': 'libra',
	'MI4s': 'aqua', 'AQUA': 'aqua',
	'MI5': 'gemini', 'MI5Global': 'gemini',
	'MI5S': 'capricorn', 'MI5SGlobal': 'capricorn',
	'MI5SPlus': 'natrium', 'NATRIUM': 'natrium', 'MI5SPlusGlobal': 'natrium',
	'MI5C': 'meri', 'MERI': 'meri',
	'MI5X': 'tiffany', 'TIFFANY': 'tiffany',
	"FLAMEINGlobal":"flame",
	"flame_in_global":"flame",
	"BERYLTWGlobal":"beryl",
	"beryl_tw_global":"beryl",
	"BERYLGlobal":"beryl",
	"beryl_global":"beryl",
	"BERYLDCGlobal":"beryl",
	"beryl_dc_global":"beryl",
	"BERYLEEAGlobal":"beryl",
	"beryl_eea_global":"beryl",
	"rodin_global":"rodin",
	"rodin_eea_global":"rodin",
	"RIDONGlobal":"rodin",
	"RIDONEEAGlobal":"rodin",
	'MI6': 'sagit', 'MI6Alpha': 'sagit', 'MI6Global': 'sagit',
	'MI6X': 'wayne',
	'MI8': 'dipper', 'DIPPER': 'dipper', 'MI8Global': 'dipper', 'MI8RUGlobal': 'dipper',
	'MI8UD': 'equuleus', 'EQUULEUS': 'equuleus', 'MI8UDGlobal': 'equuleus', 'MI8ProRUGlobal': 'equuleus',
	'MI8Explorer': 'ursa',
	'MI8Lite': 'platina', 'PLATINA': 'platina', 'MI8LiteGlobal': 'platina', 'PLATINARUGlobal': 'platina',
	'CEPHEUS': 'cepheus',
	'CEPHEUSGlobal': 'cepheus', 'CEPHEUSEEAGlobal': 'cepheus', 'CEPHEUSRUGlobal': 'cepheus', 'CEPHEUSLMCRGlobal': 'cepheus', 'CEPHEUSMXTCGlobal': 'cepheus',
	'CRUX': 'crux',
	'UMI': 'umi', 'UMIPRE': 'umi', 'UMIGlobal': 'umi', 'UMIEEAGlobal': 'umi', 'UMIRUGlobal': 'umi', 'UMIINGlobal': 'umi', 'UMIIDGlobal': 'umi', 'UMITRGlobal': 'umi',
	'CMI': 'cmi', 'CMIPRE': 'cmi', 'CMIGlobal': 'cmi', 'CMIEEAGlobal': 'cmi',
	'MONETTWGlobal': 'monet', 'MONETGlobal': 'monet', 'MONETEEAGlobal': 'monet', 'MONETJPKDGlobal': 'monet', 'MONETKRGUGlobal': 'monet', 'MONETKRKTGlobal': 'monet', 'MONETKRSKGlobal': 'monet',
	'VANGOGH': 'vangogh', 'VANGOGHPRE': 'vangogh',
	'CAS': 'cas', 'CASPRE': 'cas',
	'VENUS': 'venus', 'VENUSPRE': 'venus', 'VENUSTWGlobal': 'venus', 'VENUSGlobal': 'venus', 'VENUSEEAGlobal': 'venus', 'VENUSRUGlobal': 'venus', 'VENUSIDGlobal': 'venus', 'VENUSTRGlobal': 'venus', 'VENUSMXTCGlobal': 'venus',
	'HAYDN': 'haydn', 'HAYDNPRE': 'haydn', 'HAYDNGlobal': 'haydn', 'HAYDNEEAGlobal': 'haydn', 'HAYDNINGlobal': 'haydn',
	'THYME': 'thyme', 'THYMEPRE': 'thyme',
	'COURBETGlobal': 'courbet', 'COURBETEEAGlobal': 'courbet', 'COURBETRUGlobal': 'courbet', 'COURBETINGlobal': 'courbet', 'COURBETIDGlobal': 'courbet', 'COURBETTRGlobal': 'courbet', 'COURBETLMCRGlobal': 'courbet', 'COURBETMXTCGlobal': 'courbet',
	'STAR': 'star', 'STARPRE': 'star', 'STAREPXY': 'star', 'STARGlobal': 'star', 'STAREEAGlobal': 'star', 'STARINGlobal': 'star', 'STARIDGlobal': 'star',
	'RENOIR': 'renoir', 'RENOIRPRE': 'renoir', 'RENOIREPYY': 'renoir', 'RENOIRTWGlobal': 'renoir', 'RENOIRGlobal': 'renoir', 'RENOIREEAGlobal': 'renoir', 'RENOIRRUGlobal': 'renoir', 'RENOIRLMCRGlobal': 'renoir', 'RENOIRMXTCGlobal': 'renoir', 'RENOIRCLENGlobal': 'renoir', 'RENOIRJPGlobal': 'renoir',
	'AGATETWGlobal': 'agate', 'AGATEGlobal': 'agate', 'AGATEEEAGlobal': 'agate', 'AGATERUGlobal': 'agate', 'AGATEIDGlobal': 'agate', 'AGATETRGlobal': 'agate', 'AGATECLENGlobal': 'agate', 'AGATEMXATGlobal': 'agate',
	'VILITWGlobal': 'vili', 'VILIGlobal': 'vili', 'VILIEEAGlobal': 'vili', 'VILIRUGlobal': 'vili', 'VILIINGlobal': 'vili', 'VILIIDGlobal': 'vili', 'VILITRGlobal': 'vili', 'VILIJPGlobal': 'vili', 'VILICLENGlobal': 'vili', 'VILIMXATGlobal': 'vili',
	'LISA': 'lisa', 'LISAPRE': 'lisa', 'MONAPRE': 'mona', 'LISATWGlobal': 'lisa', 'LISAGlobal': 'lisa', 'LISAEEAGlobal': 'lisa', 'LISARUGlobal': 'lisa', 'LISAINGlobal': 'lisa', 'LISATRGlobal': 'lisa', 'LISACLENGlobal': 'lisa', 'LISAMXTCGlobal': 'lisa', 'LISAMXATGlobal': 'lisa',
	'PISSARROINGlobal': 'pissarro', 'PISSARROINFKGlobal': 'pissarroin',
	'CUPID': 'cupid', 'CUPIDEPXY': 'cupid', 'CUPIDTWGlobal': 'cupid', 'CUPIDGlobal': 'cupid', 'CUPIDEEAGlobal': 'cupid', 'CUPIDRUGlobal': 'cupid', 'CUPIDIDGlobal': 'cupid', 'CUPIDTRGlobal': 'cupid', 'CUPIDLMCRGlobal': 'cupid', 'CUPIDMXATGlobal': 'cupid',
	'ZEUS': 'zeus', 'ZEUSEPXY': 'zeus', 'ZEUSEPSTDEE': 'zeus', 'ZEUSTWGlobal': 'zeus', 'ZEUSGlobal': 'zeus', 'ZEUSEEAGlobal': 'zeus', 'ZEUSRUGlobal': 'zeus', 'ZEUSINGlobal': 'zeus', 'ZEUSIDGlobal': 'zeus', 'ZEUSTRGlobal': 'zeus',
	'PSYCHE': 'psyche', 'PSYCHEPRE': 'psyche', 'PSYCHETWGlobal': 'psyche', 'PSYCHEGlobal': 'psyche', 'PSYCHEEEAGlobal': 'psyche', 'PSYCHERUGlobal': 'psyche',
	'DAUMIER': 'daumier',
	'MAYFLY': 'mayfly', 'MAYFLYDEMO': 'mayfly',
	'UNICORN': 'unicorn',
	'THOR': 'thor',
	'XUNIDGlobal': 'xun',
	'TAOYAOTWGlobal': 'taoyao', 'TAOYAOGlobal': 'taoyao', 'TAOYAOEEAGlobal': 'taoyao', 'TAOYAORUGlobal': 'taoyao', 'TAOYAOIDGlobal': 'taoyao', 'TAOYAOTRGlobal': 'taoyao', 'TAOYAOLMCRGlobal': 'taoyao', 'TAOYAOCLENGlobal': 'taoyao',
	'PLATOTWGlobal': 'plato', 'PLATOGlobal': 'plato', 'PLATOEEAGlobal': 'plato', 'PLATORUGlobal': 'plato', 'PLATOIDGlobal': 'plato', 'PLATOTRGlobal': 'plato', 'PLATOCLENGlobal': 'plato', 'PLATOLMCRGlobal': 'plato',
	'FUXI': 'fuxi', 'FUXIEPSTDEE': 'fuxi', 'FUXITWGlobal': 'fuxi', 'FUXIGlobal': 'fuxi', 'FUXIEEAGlobal': 'fuxi', 'FUXIRUGlobal': 'fuxi', 'FUXITRGlobal': 'fuxi',
	'NUWA': 'nuwa', 'NUWAEPSTDEE': 'nuwa', 'NUWATWGlobal': 'nuwa', 'NUWAGlobal': 'nuwa', 'NUWAEEAGlobal': 'nuwa', 'NUWARUGlobal': 'nuwa', 'NUWATRGlobal': 'nuwa', 'NUWAINGlobal': 'nuwa',
	'MI8SE': 'sirius', 'SIRIUS': 'sirius',
	'GRUS': 'grus', 'GRUSGlobal': 'grus', 'GRUSEEAGlobal': 'grus', 'GRUSRUGlobal': 'grus',
	'PYXIS': 'pyxis', 'PYXISGlobal': 'pyxis', 'PYXISEEAGlobal': 'pyxis', 'PYXISRUGlobal': 'pyxis',
	'VELA': 'vela',
	'LAURUS': 'laurus',
	'TUCANA': 'tucana', 'TUCANAGlobal': 'tucana', 'TUCANAEEAGlobal': 'tucana', 'TUCANARUGlobal': 'tucana', 'TUCANAIDGlobal': 'tucana', 'TUCANAMXTCGlobal': 'tucana',
	'MINote': 'virgo', 'MINoteGlobal': 'virgo',
	'MINoteCT': 'virgo_lte_ct',
	'MINotePro': 'leo',
	'MINote2': 'scorpio', 'MINote2Global': 'scorpio',
	'MINote3': 'jason', 'JASON': 'jason', 'MINote3Global': 'jason',
	'TOCOGlobal': 'toco', 'TOCOEEAGlobal': 'toco', 'TOCORUGlobal': 'toco', 'TOCOTRGlobal': 'toco',
	'MIMAX': 'hydrogen',
	'MIMAXGlobal': 'hydrogen',
	'MIMAX652': 'helium', 'MIMAXPro': 'helium', 'MIMAX652Global': 'helium',
	'MIMAX2': 'oxygen', 'OXYGEN': 'oxygen', 'MIMAX2Global': 'oxygen',
	'MIMAX3': 'nitrogen', 'NITROGEN': 'nitrogen', 'MIMAX3Global': 'nitrogen', 'NITROGENRUGlobal': 'nitrogen',
	'MIMIX': 'lithium', 'MIMIXGlobal': 'lithium',
	'MIMIX2': 'chiron', 'CHIRON': 'chiron', 'MIMIX2Global': 'chiron',
	'MIMIX2S': 'polaris', 'POLARIS': 'polaris', 'MIMIX2SGlobal': 'polaris', 'MIMIX2SRUGlobal': 'polaris',
	'MIMIX3': 'perseus', 'MIMIX3Global': 'perseus', 'PERSEUSH3GGlobal': 'perseus', 'MIMIX3RUGlobal': 'perseus',
	'ANDROMEDA': 'andromeda', 'ANDROMEDAGlobal': 'andromeda', 'ANDROMEDAEEAGlobal': 'andromeda',
	'CETUS': 'cetus', 'CETUSPRE': 'cetus',
	'ODIN': 'odin', 'ODINPRE': 'odin',
	'ZIZHAN': 'zizhan',
	'MIPAD': 'mocha', 'MOCHA': 'mocha', 'MIPADGlobal': 'mocha', 'MOCHAGlobal': 'mocha',
	'MIPAD2': 'latte',
	'MIPAD3': 'cappu',
	'SKYGlobal': 'sky',
	'GARNET': 'garnet',
	'ZIRCON': 'zircon',
	'GOLD': 'gold',
	'MIPAD4': 'clover', 'CLOVER': 'clover',
	'NABU': 'nabu', 'NABUPRE': 'nabu', 'NABUDEMO': 'nabu', 'NABUEPLITEE': 'nabu', 'NABUTWGlobal': 'nabu', 'NABUGlobal': 'nabu', 'NABUEEAGlobal': 'nabu', 'NABURUGlobal': 'nabu', 'NABUINGlobal': 'nabu', 'NABUTRGlobal': 'nabu', 'NABUEPSTDEE': 'nabu',
	'ELISH': 'elish', 'ELISHPRE': 'elish', 'ELISHEPSTDEE': 'elish',
	'ENUMA': 'enuma', 'ENUMAPRE': 'enuma', 'ENUMAEPTBKJ': 'enuma', 'ENUMADEMO': 'enuma',
	'DAGU': 'dagu', 'DAGUDEMO': 'dagu',
	'MONA': 'mona',
	'ZIJIN': 'zijin',
	'ZIYI': 'ziyi', 'ZIYITWGlobal': 'ziyi', 'ZIYIGlobal': 'ziyi', 'ZIYIEEAGlobal': 'ziyi', 'ZIYIRUGlobal': 'ziyi', 'ZIYITRGlobal': 'ziyi',
	'TISSOT': 'tissot',
	'JASMINEGlobal': 'jasmine',
	'DAISYGlobal': 'daisy',
	'LAURELSPROUTGlobal': 'laurel', 'LAURELSPROUTEEAGlobal': 'laurel',
	'MIPLAY': 'lotus', 'LOTUS': 'lotus', 'MIPLAYGlobal': 'lotus', 'MIPLAYRUGlobal': 'lotus',
	'HMTD': 'wt93007', 'HM2': 'wt93007',
	'HMW': 'wt98007', 'HM2W': 'wt98007', 'HM2WHK': 'wt98007', 'HM2WTW': 'wt98007', 'HMWSGGlobal': 'wt98007', 'HMWSGP': 'wt98007', 'HM2WSGP': 'wt98007', 'HMWGlobal': 'wt98007', 'HM2WGlobal': 'wt98007',
	'HM1SWC': 'armani', 'H2A': 'armani', 'HM1SWCGlobal': 'armani', 'H2AGlobal': 'armani',
	'HM1STD': 'wt93807', 'H2S82TD': 'wt93807', 'HM1SLTE': 'wt96007', 'HM2014501': 'wt96007', 'WT96007': 'wt96007',
	'HM2XTD': 'wt86047', 'HM2014813': 'wt86047',
	'HM2XWC': 'wt88047', 'HM2014811': 'wt88047', 'HM2XWCGlobal': 'wt88047', 'HM2014811Global': 'wt88047',
	'HM2XTDPro': 'wt86047_pro', 'HM2XWCPro': 'wt88047_pro', 'HM2XWCProGlobal': 'wt88047_pro',
	'HM2A': 'lte26007', 'HM2XLCLTE': 'lte26007',
	'HM3': 'ido_xhdpi', 'HM3Global': 'ido_xhdpi',
	'HM3S': 'land', 'LAND': 'land', 'HM3SGlobal': 'land',
	'HM4': 'prada', 'PRADA': 'prada', 'HM4Global': 'prada',
	'HM4Pro': 'markw', 'MARKW': 'markw', 'HM4ProGlobal': 'markw',
	'HM4A': 'rolex', 'ROLEX': 'rolex', 'HM4AGlobal': 'rolex',
	'HM4X': 'santoni', 'HM4XGlobal': 'santoni',
	'HM5': 'rosy', 'ROSY': 'rosy', 'HM5Global': 'rosy', 'HM5RUGlobal': 'rosy',
	'HM5A': 'riva', 'RIVA': 'riva', 'HM5AGlobal': 'riva',
	'HM5Plus': 'vince', 'VINCE': 'vince', 'HM5PlusGlobal': 'vince', 'HM5PlusRUGlobal': 'vince',
	'HM6': 'cereus', 'CEREUS': 'cereus', 'HM6Global': 'cereus', 'HM6RUGlobal': 'cereus', 'CEREUSRUGlobal': 'cereus',
	'HM6A': 'cactus', 'CACTUS': 'cactus', 'HM6AGlobal': 'cactus', 'CACTUSGlobal': 'cactus', 'HM6ARUGlobal': 'cactus', 'CACTUSRUGlobal': 'cactus',
	'HM6Pro': 'sakura', 'SAKURA': 'sakura', 'HM6ProINGlobal': 'sakura', 'SAKURAINDIAGlobal': 'sakura',
	'ONCLITE': 'onclite', 'ONCLITEGlobal': 'onclite', 'ONCLITEEEAGlobal': 'onclite', 'ONCLITERUGlobal': 'onclite', 'ONCLITEINGlobal': 'onclite', 'ONCLITEMXTCGlobal': 'onclite',
	'PINE': 'pine', 'PINEGlobal': 'pine', 'PINEEEAGlobal': 'pine', 'PINERUGlobal': 'pine', 'PINEINGlobal': 'pine',
	'OLIVE': 'olive',
	'OLIVEGlobal': 'olive', 'OLIVEEEAGlobal': 'olive', 'OLIVERUGlobal': 'olive', 'OLIVEINGlobal': 'olive', 'OLIVEIDGlobal': 'olive',
	'OLIVELITE': 'olivelite', 'OLIVELITEGlobal': 'olivelite', 'OLIVELITEEEAGlobal': 'olivelite', 'OLIVELITERUGlobal': 'olivelite', 'OLIVELITEINGlobal': 'olivelite', 'OLIVELITEIDGlobal': 'olivelite', 'OLIVELITEMXTCGlobal': 'olivelite',
	'OLIVEWOODINGlobal': 'olivewood', 'OLIVEWOODIDGlobal': 'olivewood',
	'ATOM': 'atom', 'ATOMPRE': 'atom',
	'BOMB': 'bomb', 'BOMBPRE': 'bomb',
	'LANCELOT': 'lancelot', 'LANCELOTGlobal': 'lancelot', 'LANCELOTEEAGlobal': 'lancelot', 'LANCELOTRUGlobal': 'lancelot', 'LANCELOTINGlobal': 'lancelot', 'LANCELOTIDGlobal': 'lancelot', 'LANCELOTTRGlobal': 'lancelot', 'LANCELOTCLENGlobal': 'lancelot', 'LANCELOTMXTCGlobal': 'lancelot', 'LANCELOTMXATGlobal': 'lancelot', 'LANCELOTLMCRGlobal': 'lancelot',
	'DANDELION': 'dandelion', 'DANDELIONGlobal': 'dandelion', 'DANDELIONEEAGlobal': 'dandelion', 'DANDELIONRUGlobal': 'dandelion', 'DANDELIONINGlobal': 'dandelion', 'DANDELIONIDGlobal': 'dandelion', 'DANDELIONTRGlobal': 'dandelion', 'DANDELIONMXTCGlobal': 'dandelion', 'DANDELIONMXATGlobal': 'dandelion', 'DANDELIONLMCRGlobal': 'dandelion', 'DANDELIONZAMTGlobal': 'dandelion',
	'ANGELICAGlobal': 'angelica', 'ANGELICAEEAGlobal': 'angelica', 'ANGELICAININGlobal': 'angelica', 'ANGELICAIDGlobal': 'angelica', 'ANGELICATRGlobal': 'angelica', 'ANGELICAMXTCGlobal': 'angelica', 'ANGELICAMXATGlobal': 'angelica', 'ANGELICANGlobal': 'angelican', 'ANGELICANEEAGlobal': 'angelican', 'ANGELICANRUGlobal': 'angelican',
	'CATTAILINGlobal': 'cattail',
	'DANDELIONC3L2': 'dandelion_c3l2', 'DANDELIONC3L2TWGlobal': 'dandelion_c3l2', 'DANDELIONC3L2Global': 'dandelion_c3l2', 'DANDELIONC3L2EEAGlobal': 'dandelion_c3l2', 'DANDELIONC3L2RUGlobal': 'dandelion_c3l2', 'DANDELIONC3L2INGlobal': 'dandelion_c3l2', 'DANDELIONC3L2IDGlobal': 'dandelion_c3l2', 'DANDELIONC3L2CLENGlobal': 'dandelion_c3l2', 'DANDELIONC3L2MXATGlobal': 'dandelion_c3l2', 'DANDELIONC3L2LMCRGlobal': 'dandelion_c3l2', 'DANDELIONC3L2ZAMTGlobal': 'dandelion_c3l2',
	'FOGTWGlobal': 'fog', 'FOGGlobal': 'fog', 'FOGEEAGlobal': 'fog', 'FOGRUGlobal': 'fog', 'FOGINGlobal': 'fog', 'FOGIDGlobal': 'fog', 'FOGTRGlobal': 'fog', 'FOGCLENGlobal': 'fog', 'FOGMXATGlobal': 'fog', 'FOGLMCRGlobal': 'fog', 'FOGZAMTGlobal': 'fog',
	'HMNoteTD': 'lcsh92_wet_xm_td', 'H3TD': 'lcsh92_wet_xm_td',
	'HMNoteW': 'lcsh92_wet_jb9', 'H3W': 'lcsh92_wet_jb9', 'HMNoteWGlobal': 'lcsh92_wet_jb9', 'H3WGlobal': 'lcsh92_wet_jb9',
	'HMNoteLTE': 'dior', 'H3LTE': 'dior', 'HMNoteLTEGlobal': 'dior', 'H3LTEGlobal': 'dior',
	'HMNote1S': 'gucci', 'GUCCI': 'gucci', 'HMNote1SGlobal': 'gucci',
	'HMNote2': 'hermes', 'HERMES': 'hermes', 'HMNote2Global': 'hermes',
	'HMNote3': 'hennessy',
	'HMNote3Pro': 'kenzo', 'HMNote3CT': 'kenzo', 'HMNote3ProGlobal': 'kenzo', 'HMNote3CTGlobal': 'kenzo',
	'HMNote3ProtwGlobal': 'kate',
	'HMNote4': 'nikel', 'HMNote4Global': 'nikel',
	'HMNote4X': 'mido', 'HMNote4XGlobal': 'mido', 'MIDOGlobal': 'mido',
	'HMNote5ALITE': 'ugglite', 'UGGLITE': 'ugglite', 'HMNote5ALITEGlobal': 'ugglite',
	'HMNote5A': 'ugg', 'HMNote5AGlobal': 'ugg',
	'HMNote5': 'whyred', 'WHYRED': 'whyred', 'HMNote5Global': 'whyred', 'HMNote5HMNote5ProGlobal': 'whyred', 'WHYREDGlobal': 'whyred', 'HMNote5RUGlobal': 'whyred',
	'HMNote6ProGlobal': 'tulip', 'TULIPGlobal': 'tulip', 'HMNote6ProRUGlobal': 'tulip',
	'LAVENDER': 'lavender', 'LAVENDERGlobal': 'lavender', 'LAVENDEREEAGlobal': 'lavender', 'LAVENDERRUGlobal': 'lavender', 'LAVENDERINGlobal': 'lavender', 'LAVENDERMXTCGlobal': 'lavender',
	'VIOLET': 'violet', 'VIOLETINGlobal': 'violet',
	'GINKGO': 'ginkgo', 'GINKGOGlobal': 'ginkgo', 'GINKGOEEAGlobal': 'ginkgo', 'GINKGORUGlobal': 'ginkgo', 'GINKGOINGlobal': 'ginkgo', 'GINKGOIDGlobal': 'ginkgo', 'GINKGOMXTCGlobal': 'ginkgo',
	'BEGONIA': 'begonia', 'BEGONIAGlobal': 'begonia', 'BEGONIAEEAGlobal': 'begonia', 'BEGONIARUGlobal': 'begonia', 'BEGONIAININGlobal': 'begonia', 'BEGONIAIDGlobal': 'begonia', 'BEGONIAMXTCGlobal': 'begonia',
	'WILLOWGlobal': 'willow', 'WILLOWEEAGlobal': 'willow', 'WILLOWRUGlobal': 'willow', 'BILOBAGlobal': 'biloba', 'BILOBAEEAGlobal': 'biloba', 'BILOBARUGlobal': 'biloba',
	'MERLIN': 'merlin', 'MERLINTWGlobal': 'merlin', 'MERLINGlobal': 'merlin', 'MERLINEEAGlobal': 'merlin', 'MERLINRUGlobal': 'merlin', 'MERLININGlobal': 'merlin', 'MERLINIDGlobal': 'merlin', 'MERLINTRGlobal': 'merlin', 'MERLINCLENGlobal': 'merlin', 'MERLINMXTCGlobal': 'merlin', 'MERLINMXATGlobal': 'merlin', 'MERLINLMCRGlobal': 'merlin',
	'LIME': 'lime', 'LIMEPRE': 'lime', 'LIMETWGlobal': 'lime', 'LIMEGlobal': 'lime', 'LIMEEEAGlobal': 'lime', 'LIMERUGlobal': 'lime', 'LIMEINGlobal': 'lime', 'LIMEIDGlobal': 'lime', 'LIMETRGlobal': 'lime', 'LIMEMXTCGlobal': 'lime', 'LIMELMCRGlobal': 'lime',
	'CANNON': 'cannon', 'CANNONPRE': 'cannon', 'CANNONYUNKE': 'cannon', 'CANNONGTWGlobal': 'cannon', 'CANNONGGlobal': 'cannon', 'CANNONGEEAGlobal': 'cannon', 'CANNONGRUGlobal': 'cannon', 'CANNONGTRGlobal': 'cannon',
	'GAUGUIN': 'gauguin', 'GAUGUINPRE': 'gauguin', 'GAUGUINTWGlobal': 'gauguin', 'GAUGUINGlobal': 'gauguin', 'GAUGUINEEAGlobal': 'gauguin', 'GAUGUININGlobal': 'gauguin', 'GAUGUINTRGlobal': 'gauguin',
	'JOYEUSETWGlobal': 'joyeuse', 'JOYEUSEGlobal': 'joyeuse', 'JOYEUSEEEAGlobal': 'joyeuse', 'JOYEUSERUGlobal': 'joyeuse', 'JOYEUSEIDGlobal': 'joyeuse', 'JOYEUSETRGlobal': 'joyeuse', 'JOYEUSECLENGlobal': 'joyeuse',
	'EXCALIBURINGlobal': 'excalibur',
	'CURTANAGlobal': 'curtana', 'CURTANAEEAGlobal': 'curtana', 'CURTANARUGlobal': 'curtana', 'CURTANAINGlobal': 'curtana', 'CURTANATRGlobal': 'curtana', 'CURTANAMXATGlobal': 'curtana',
	'MOJITOGlobal': 'mojito', 'MOJITOEEAGlobal': 'mojito', 'MOJITORUGlobal': 'mojito', 'MOJITOINGlobal': 'mojito', 'MOJITOIDGlobal': 'mojito', 'MOJITOTRGlobal': 'mojito',
	'CURTANAINRFGlobal': 'curtana_in_rf',
	'SWEETTWGlobal': 'sweet', 'SWEETGlobal': 'sweet', 'SWEETEEAGlobal': 'sweet', 'SWEETRUGlobal': 'sweet', 'SWEETININGlobal': 'sweet', 'SWEETIDGlobal': 'sweet', 'SWEETTRGlobal': 'sweet', 'SWEETCLENGlobal': 'sweet', 'SWEETMXTCGlobal': 'sweet', 'SWEETMXATGlobal': 'sweet', 'SWEETLMCRGlobal': 'sweet', 'SWEETZAVCGlobal': 'sweet',
	'SWEETK6AGlobal': 'sweet_k6a', 'SWEETK6AEEAGlobal': 'sweet_k6a', 'SWEETK6ARUGlobal': 'sweet_k6a',
	'CAMELLIA': 'camellia', 'CAMELLIAPRE': 'camellia', 'CAMELLIAEPSTDEE': 'camellia', 'CAMELLIANTWGlobal': 'camellia', 'CAMELLIANGlobal': 'camellia', 'CAMELLIANEEAGlobal': 'camellia', 'CAMELLIANRUGlobal': 'camellia', 'CAMELLIAINGlobal': 'camellia', 'CAMELLIANIDGlobal': 'camellia', 'CAMELLIANTRGlobal': 'camellia', 'CAMELLIANTHASGlobal': 'camellia', 'CAMELLIANCLENGlobal': 'camellia', 'CAMELLIANLMCRGlobal': 'camellia', 'CAMELLIANMXATGlobal': 'camellia',
	'CHOPIN': 'chopin', 'CHOPINPRE': 'chopin', 'CHOPINDEMO': 'chopin', 'CHOPINEPKYWL': 'chopin', 'CHOPINGlobal': 'chopin', 'CHOPINIDGlobal': 'chopin', 'CHOPINTRGlobal': 'chopin',
	'LILACJPGlobal': 'lilac',
	'SELENE': 'selene', 'SELENES': 'selene', 'SELENEEPTLY': 'selene', 'SELENETWGlobal': 'selene', 'SELENEGlobal': 'selene', 'SELENEEEAGlobal': 'selene', 'SELENERUGlobal': 'selene', 'SELENEINGlobal': 'selene', 'SELENEIDGlobal': 'selene', 'SELENETRGlobal': 'selene', 'SELENEMXATGlobal': 'selene', 'SELENELMCRGlobal': 'selene',
	'EVERGO': 'evergo', 'EVERGOPRE': 'evergo', 'EVERGOEPCQRCB': 'evergo', 'EVERGOEPEC': 'evergo', 'EVERGOEPSTDEE': 'evergo', 'EVERGOEPSXHT': 'evergo', 'EVERGOEPYFAN': 'evergo', 'EVERGOEPYX': 'evergo', 'EVERGOINGlobal': 'evergo',
	'PISSARRO': 'pissarro', 'PISSARROPRE': 'pissarro', 'PISSARROTWGlobal': 'pissarro', 'PISSARROGlobal': 'pissarro', 'PISSARROEEAGlobal': 'pissarro', 'PISSARRORUGlobal': 'pissarro', 'PISSARROTRGlobal': 'pissarro',
	'SPESGlobal': 'spes', 'SPESINGlobal': 'spes', 'SPESTRGlobal': 'spes', 'SPESCLENGlobal': 'spes', 'SPESMXATGlobal': 'spes', 'SPESLMCRGlobal': 'spes', 'SPESLMMSGlobal': 'spes', 'SPESNGlobal': 'spesn', 'SPESNEEAGlobal': 'spesn', 'SPESNRUGlobal': 'spesn', 'SPESNIDGlobal': 'spesn', 'SPESNZAMTGlobal': 'spesn',
	'VEUX': 'veux', 'VEUXEPSTDEE': 'veux', 'VEUXTWGlobal': 'veux', 'VEUXGlobal': 'veux', 'VEUXEEAGlobal': 'veux', 'VEUXRUGlobal': 'veux', 'VEUXINGlobal': 'veux', 'VEUXIDGlobal': 'veux', 'VEUXTRGlobal': 'veux', 'VEUXJPGlobal': 'veux', 'VEUXCLENGlobal': 'veux', 'VEUXLMCRGlobal': 'veux', 'VEUXMXATGlobal': 'veux',
	'FLEURTWGlobal': 'fleur', 'FLEURGlobal': 'fleur', 'FLEUREEAGlobal': 'fleur', 'FLEURRUGlobal': 'fleur', 'FLEURINGlobal': 'fleur', 'FLEURIDGlobal': 'fleur', 'FLEURTRGlobal': 'fleur', 'FLEURCLENGlobal': 'fleur', 'FLEURLMCRGlobal': 'fleur', 'FLEURMXATGlobal': 'fleur', 'FLEURLMMSGlobal': 'fleur',
	'VIVATWGlobal': 'viva', 'VIVAGlobal': 'viva', 'VIVAEEAGlobal': 'viva', 'VIVARUGlobal': 'viva', 'VIVAIDGlobal': 'viva', 'VIVATRGlobal': 'viva', 'VIVALMCRGlobal': 'viva', 'VIVALMMSGlobal': 'viva', 'VIVAZAMTGlobal': 'viva', 'VIDAINGlobal': 'vida',
	'LIGHT': 'light', 'LIGHTEPSTDCE': 'light', 'LIGHTEPXY': 'light', 'LIGHTEPXDJA': 'light', 'LIGHTEPSTDEE': 'light', 'LIGHTTWGlobal': 'light', 'LIGHTGlobal': 'light', 'LIGHTEEAGlobal': 'light', 'LIGHTRUGlobal': 'light', 'LIGHTINGlobal': 'light', 'LIGHTIDGlobal': 'light', 'LIGHTTRGlobal': 'light', 'LIGHTTHASGlobal': 'light', 'LIGHTCLENGlobal': 'light', 'LIGHTLMCRGlobal': 'light',
	'LIGHTCM': 'lightcm', 'LIGHTCMEPSTDEE': 'lightcm',
	'OPALTWGlobal': 'opal', 'OPALGlobal': 'opal', 'OPALEEAGlobal': 'opal', 'OPALRUGlobal': 'opal', 'OPALCLENGlobal': 'opal', 'OPALMXATGlobal': 'opal', 'OPALLMCRGlobal': 'opal',
	'XAGA': 'xaga', 'XAGATWGlobal': 'xaga', 'XAGAGlobal': 'xaga', 'XAGAEEAGlobal': 'xaga', 'XAGARUGlobal': 'xaga', 'XAGAINGlobal': 'xaga', 'XAGATRGlobal': 'xaga',
	'SUNSTONE': 'sunstone', 'SUNSTONEEPSTDEE': 'sunstone', 'SUNSTONEINGlobal': 'sunstone', 'SUNSTONEGlobal': 'sunstone', 'SUNSTONEEEAGlobal': 'sunstone',
	'RUBY': 'ruby', 'RUBYEPSTDEE': 'ruby', 'RUBYINGlobal': 'ruby', 'RUBYGlobal': 'ruby', 'RUBYIDGlobal': 'ruby', 'RUBYTWGlobal': 'ruby', 'RUBYEEAGlobal': 'ruby',
	'REDWOOD': 'redwood', 'REDWOODTWGlobal': 'redwood', 'REDWOODGlobal': 'redwood', 'REDWOODEEAGlobal': 'redwood', 'REDWOODRUGlobal': 'redwood', 'REDWOODINGlobal': 'redwood', 'REDWOODTRGlobal': 'redwood',
	'DAVINCI': 'davinci', 'DAVINCIGlobal': 'davinci', 'DAVINCIEEAGlobal': 'davinci', 'DAVINCIRUGlobal': 'davinci', 'DAVINCIININGlobal': 'davinci',
	'RAPHAEL': 'raphael', 'RAPHAELGlobal': 'raphael', 'RAPHAELEEAGlobal': 'raphael', 'RAPHAELRUGlobal': 'raphael', 'RAPHAELININGlobal': 'raphael',
	'RAPHAELS': 'raphaels',
	'PHOENIX': 'phoenix', 'PHOENIXPRE': 'phoenix', 'PHOENIXININGlobal': 'phoenix',
	'PICASSO': 'picasso', 'PICASSOPRE': 'picasso',
	'PICASSO48M': 'picasso_48m', 'PICASSO48MPRE': 'picasso_48m',
	'LMI': 'lmi', 'LMIPRE': 'lmi', 'LMIGlobal': 'lmi', 'LMIEEAGlobal': 'lmi', 'LMIRUGlobal': 'lmi', 'LMIIDGlobal': 'lmi', 'LMITRGlobal': 'lmi',
	'CEZANNE': 'cezanne', 'CEZANNEPRE': 'cezanne',
	'APOLLO': 'apollo', 'APOLLOPRE': 'apollo', 'APOLLOTWGlobal': 'apollo', 'APOLLOGlobal': 'apollo', 'APOLLOEEAGlobal': 'apollo', 'APOLLORUGlobal': 'apollo', 'APOLLOINGlobal': 'apollo', 'APOLLOIDGlobal': 'apollo', 'APOLLOTRGlobal': 'apollo', 'APOLLOCLENGlobal': 'apollo',
	'ALIOTH': 'alioth', 'ALIOTHPRE': 'alioth', 'ALIOTHEPYUNKE': 'alioth', 'ALIOTHTWGlobal': 'alioth', 'ALIOTHGlobal': 'alioth', 'ALIOTHEEAGlobal': 'alioth', 'ALIOTHRUGlobal': 'alioth', 'ALIOTHINGlobal': 'alioth', 'ALIOTHIDGlobal': 'alioth', 'ALIOTHTRGlobal': 'alioth',
	'ARES': 'ares', 'ARESPRE': 'ares', 'ARESINGlobal': 'ares',
	'MUNCH': 'munch', 'MUNCHTWGlobal': 'munch', 'MUNCHGlobal': 'munch', 'MUNCHEEAGlobal': 'munch', 'MUNCHRUGlobal': 'munch', 'MUNCHINGlobal': 'munch', 'MUNCHIDGlobal': 'munch', 'MUNCHTRGlobal': 'munch',
	'INGRES': 'ingres', 'INGRESTWGlobal': 'ingres', 'INGRESGlobal': 'ingres', 'INGRESEEAGlobal': 'ingres', 'INGRESRUGlobal': 'ingres', 'INGRESIDGlobal': 'ingres', 'INGRESTRGlobal': 'ingres',
	'RUBENS': 'rubens', 'RUBENSEPSTDEE': 'rubens', 'RUBENSDEMO': 'rubens',
	'MATISSE': 'matisse', 'MATISSEEPSTDEE': 'matisse',
	'DITING': 'diting', 'DITINGTWGlobal': 'diting', 'DITINGGlobal': 'diting', 'DITINGEEAGlobal': 'diting', 'DITINGRUGlobal': 'diting', 'DITINGTRGlobal': 'diting', 'DITINGCLENGlobal': 'diting', 'DITINGLMCRGlobal': 'diting', 'DITINGMXATGlobal': 'diting', 'DITINGJPGlobal': 'diting', 'DITINGEPSTDEE': 'diting',
	'MONDRIAN': 'mondrian', 'MONDRIANEPSTDEE': 'mondrian',
	'SOCRATES': 'socrates',
	'REMBRANDT': 'rembrandt',
	'YUNLUO': 'yunluo', 'YUNLUOTWGlobal': 'yunluo', 'YUNLUOGlobal': 'yunluo', 'YUNLUOEEAGlobal': 'yunluo', 'YUNLUORUGlobal': 'yunluo', 'YUNLUOINGlobal': 'yunluo', 'YUNLUOIDGlobal': 'yunluo', 'YUNLUOTRGlobal': 'yunluo',
	'HMPro': 'omega', 'OMEGA': 'omega',
	'HMS2': 'ysl', 'YSL': 'ysl', 'HMS2Global': 'ysl', 'HMS2RUGlobal': 'ysl', 'HMS2CLMovistarGlobal': 'ysl',
	'TIAREGlobal': 'tiare', 'TIAREEEAGlobal': 'tiare', 'TIARERUGlobal': 'tiare', 'TIAREINGlobal': 'tiare',
	'ONCINGlobal': 'onc',
	'ICETWGlobal': 'ice', 'ICEGlobal': 'ice', 'ICEEEAGlobal': 'ice', 'ICERUGlobal': 'ice', 'ICEINGlobal': 'ice', 'ICEIDGlobal': 'ice',
	'ANGELICAININRFGlobal': 'angelicain',
	'FROSTTWGlobal': 'frost', 'FROSTGlobal': 'frost', 'FROSTEEAGlobal': 'frost', 'FROSTRUGlobal': 'frost', 'FROSTIDGlobal': 'frost',
	'POCOF1Global': 'beryllium', 'BERYLLIUMGlobal': 'beryllium', 'POCOF1RUGlobal': 'beryllium', 'BERYLLIUMRUGlobal': 'beryllium',
	'SHIVAINGlobal': 'shiva',
	'GRAMINGlobal': 'gram',
	'CITRUSTWGlobal': 'citrus', 'CITRUSGlobal': 'citrus', 'CITRUSEEAGlobal': 'citrus', 'CITRUSRUGlobal': 'citrus', 'CITRUSINGlobal': 'citrus', 'CITRUSIDGlobal': 'citrus', 'CITRUSTRGlobal': 'citrus',
	'ROCKTWGlobal': 'rock', 'ROCKGlobal': 'rock', 'ROCKEEAGlobal': 'rock', 'ROCKRUGlobal': 'rock', 'ROCKINGlobal': 'rock', 'ROCKIDGlobal': 'rock', 'ROCKTRGlobal': 'rock',
	'ROSEMARYPTWGlobal': 'rosemary_p', 'ROSEMARYPGlobal': 'rosemary_p', 'ROSEMARYPEEAGlobal': 'rosemary_p', 'ROSEMARYPRUGlobal': 'rosemary_p', 'ROSEMARYPIDGlobal': 'rosemary_p', 'ROSEMARYPTRGlobal': 'rosemary_p',
	'SURYAGlobal': 'surya', 'SURYAEEAGlobal': 'surya', 'SURYARUGlobal': 'surya', 'SURYAINGlobal': 'surya', 'SURYAIDGlobal': 'surya', 'SURYATRGlobal': 'surya',
	'VAYUTWGlobal': 'vayu', 'VAYUGlobal': 'vayu', 'VAYUEEAGlobal': 'vayu', 'VAYURUGlobal': 'vayu', 'VAYUINGlobal': 'vayu', 'VAYUIDGlobal': 'vayu', 'VAYUTRGlobal': 'vayu',
	'MOONSTONETWGlobal': 'moonstone', 'MOONSTONEGlobal': 'moonstone', 'MOONSTONEEEAGlobal': 'moonstone', 'MOONSTONERUGlobal': 'moonstone', 'MOONSTONEINGlobal': 'moonstone', 'MOONSTONEIDGlobal': 'moonstone',
	'EARTH': 'earth', 'EARTHINGlobal': 'earth', 'EARTHCLENGlobal': 'earth', 'EARTHGlobal': 'earth', 'EARTHIDGlobal': 'earth', 'EARTHLMCRGlobal': 'earth', 'EARTHTRGlobal': 'earth', 'EARTHEEAGlobal': 'earth', 'EARTHEPSTDEE': 'earth', 'EARTHTWGlobal': 'earth',
	'ROSEMARYGlobal': 'rosemary', 'ROSEMARYLMCRGlobal': 'rosemary', 'ROSEMARYCLENGlobal': 'rosemary', 'ROSEMARYIDGlobal': 'rosemary', 'ROSEMARYMXATGlobal': 'rosemary', 'ROSEMARYMXTCGlobal': 'rosemary', 'ROSEMARYRUGlobal': 'rosemary', 'ROSEMARYTRGlobal': 'rosemary', 'ROSEMARYTWGlobal': 'rosemary', 'ROSEMARYZAMTGlobal': 'rosemary', 'ROSEMARYZAVCGlobal': 'rosemary',
	'EVERGREENGlobal': 'evergreen', 'EVERGREENRUGlobal': 'evergreen', 'EVERGREENTRGlobal': 'evergreen', 'EVERGREENTWGlobal': 'evergreen',
	'TAPASGlobal': 'tapas', 'TAPASINGlobal': 'tapas', 'TAPASTRGlobal': 'tapas',
	'TOPAZEEAGlobal': 'topaz', 'TOPAZGlobal': 'topaz', 'TOPAZIDGlobal': 'topaz', 'TOPAZTRGlobal': 'topaz',
	'WATEREEAGlobal': 'water', 'WATERGlobal': 'water', 'WATERIDGlobal': 'water', 'WATERINGlobal': 'water', 'WATERTWGlobal': 'water',
	'ISHTAR': 'ishtar', 'ISHTARGlobal': 'ishtar', 'ISHTARRUGlobal': 'ishtar', 'ISHTARTWGlobal': 'ishtar',
	'PIPA': 'pipa', 'PIPAEEAGlobal': 'pipa', 'PIPAGlobal': 'pipa', 'PIPAIDGlobal': 'pipa', 'PIPAINGlobal': 'pipa', 'PIPARUGlobal': 'pipa', 'PIPATRGlobal': 'pipa', 'PIPATWGlobal': 'pipa',
	'LIUQIN': 'liuqin',
	'MARBLE': 'marble', 'MARBLEEEAGlobal': 'marble', 'MARBLEGlobal': 'marble', 'MARBLEINGlobal': 'marble', 'MARBLEIDGlobal': 'marble', 'MARBLERUGlobal': 'marble', 'MARBLETRGlobal': 'marble', 'MARBLETWGlobal': 'marble',
	'MONETEEAHGGlobal': 'monet', 'MONETEEAORGlobal': 'monet', 'MONETEEATFGlobal': 'monet', 'MONETEEAVFGlobal': 'monet', 'MONETEEASFGlobal': 'monet', 'MONETEEATIGlobal': 'monet',
	'RENOIREEAHGGlobal': 'renoir', 'RENOIREEAORGlobal': 'renoir', 'RENOIREEATFGlobal': 'renoir', 'RENOIREEAVFGlobal': 'renoir',
	'AGATEEEAHGGlobal': 'agate', 'AGATEEEAORGlobal': 'agate', 'AGATEEEATFGlobal': 'agate', 'AGATEEEABYGlobal': 'agate', 'AGATEEEAVFGlobal': 'agate', 'AGATEEEASFGlobal': 'agate', 'AGATEEEATIGlobal': 'agate',
	'LISAEEAHGGlobal': 'lisa', 'LISAEEAORGlobal': 'lisa', 'LISAEEATFGlobal': 'lisa', 'LISAEEABYGlobal': 'lisa', 'LISAEEAVFGlobal': 'lisa', 'LISAEEASFGlobal': 'lisa', 'LISAEEATIGlobal': 'lisa',
	'MERLINEEAHGGlobal': 'merlin',
	'MERLINEEAORGlobal': 'merlin',
	'MERLINEEATFGlobal': 'merlin',
	'MERLINEEAVFGlobal': 'merlin',
	'MERLINEEASFGlobal': 'merlin', 'MERLINEEATIGlobal': 'merlin',
	'LANCELOTEEAHGGlobal': 'lancelot',
	'LANCELOTEEAORGlobal': 'lancelot',
	'FIREINGlobal': 'fire',
	'FIRETRGlobal': 'fire',
	'SKYEEAGlobal': 'sky',
	"leedsa_tw_global" : "leedsa",
	"leedsa_dc_global" : "leedsa",
	"songyuan_id_global": "songyuan",
	"brussels_ru_global" : "brussels",
	"brussels_id_global" : "brussels",
	"iolite_ru_global": "iolite",
	"iolite_id_global": "iolite",
	"iolite_tr_global": "iolite",
	"mist_dc_global": "mist",
	"zephyr_dc_global": "zephyr",
	"zephyr_ru_global": "zephyr",
	"zephyr_id_global": "zephyr",
	"brussels_in_global" : "brussels",
	"shuntian" : "shuntian",
	"hongkong" : "hongkong",
	"madrid" : "madrid",
	"zephyr_lm_cr_global": "zephyr",
	"mist_tr_global" : "mist",
	"mist_id_global" : "mist",
	"mist_lm_cr_global" : "mist",
	"iolite_lm_cr_global" : "iolite",
	"brussels_lm_cr_global" : "brussels",
	"steppe_lm_cr_global" : "steppe",
	"leedsa_lm_cr_global" : "leedsa",
	"shuntian_demo" : "shuntian",
	"hongkong_demo" : "hongkong",
	"madrid_demo" : "madrid",
	"zephyr_tr_global" : "zephyr",
	"brussels_tr_global" : "brussels",
	"pudding_ep_stdee" : "pudding",
	"rodin_tr_global":"rodin",
	'LANCELOTEEATFGlobal': 'lancelot',
	'LANCELOTEEAVFGlobal': 'lancelot',
	'DANDELIONEEATFGlobal': 'dandelion',
	'DANDELIONEEAVFGlobal': 'dandelion',
	'DANDELIONEEASFGlobal': 'dandelion',
	'DANDELIONEEATIGlobal': 'dandelion',
	'ANGELICANEEAORGlobal': 'angelican',
	'EARTHRUGlobal': 'earth',
	'ROSEMARYEEAGlobal': 'rosemary',
	'ROSEMARYINGlobal': 'rosemary',
	'EVERGOEPYUNKE': 'evergo',
	'RUBYTRGlobal': 'ruby',
	'MARBLEDEMO': 'marble',
	'TOPAZRUGlobal': 'topaz',
	'EVERGREENEEAGlobal': 'evergreen',
	'RENOIREEASFGlobal': 'renoir',
	'RENOIREEATIGlobal': 'renoir',
	'SELENEEEAHGGlobal': 'selene',
	'SELENEEEAORGlobal': 'selene',
	'SELENEEEATFGlobal': 'selene',
	'SELENEEEABYGlobal': 'selene',
	'SELENEEEAVFGlobal': 'selene',
	'SELENEEEASFGlobal': 'selene',
	'UMIEEAHGGlobal': 'umi',
	'UMIEEAORGlobal': 'umi',
	'UMIEEATFGlobal': 'umi',
	'UMIEEAVFGlobal': 'umi',
	'UMIEEASFGlobal': 'umi',
	'UMIEEATIGlobal': 'umi',
	"onyx_demo":"onyx",
	"onyx":"onyx",
	"malachite_jp_global":"malachite",
	"SERENITYEEATFGlobal":"serenity",
	"serenity_eea_tf_global":"serenity",
	"SERENITYZAMTGlobal":"serenity",
	"serenity_za_mt_global":"serenity",
	"SERENITYRUGlobal":"serenity",
	"serenity_ru_global":"serenity",
	'VENUSEEAHGGlobal': 'venus',
	'VENUSEEAORGlobal': 'venus',
	'VENUSEEATFGlobal': 'venus',
	'VENUSEEAVFGlobal': 'venus',
	'VENUSEEASFGlobal': 'venus',
	'VENUSEEATIGlobal': 'venus',
	'STAREEAORGlobal': 'star',
	'STAREEAVFGlobal': 'star',
	'VILIEEAORGlobal': 'vili',
	'VILIEEATFGlobal': 'vili',
	'VILIEEAVFGlobal': 'vili',
	'VILIEEASFGlobal': 'vili',
	'TOCOEEAORGlobal': 'toco',
	'TOCOEEATFGlobal': 'toco',
	'TOCOEEAVFGlobal': 'toco',
	'SUNSTONETWGlobal': 'sunstone',
	'RUBYRUGlobal': 'ruby',
	'ISHTAREEAGlobal': 'ishtar',
	'SEAGlobal': 'sea',
	'SEAEEAGlobal': 'sea',
	'SEARUGlobal': 'sea',
	'SEATRGlobal': 'sea',
	'MONDRIANTWGlobal': 'mondrian',
	'MONDRIANEEAGlobal': 'mondrian',
	'MONDRIANRUGlobal': 'mondrian',
	'MONDRIANTRGlobal': 'mondrian',
	'SUNSTONEDEMO': 'sunstone', 'SUNSTONEEPTKGWDL': 'sunstone',
	'ISHTARDEMO': 'ishtar',
	'MONDRIANGlobal': 'mondrian',
	'YUECHU': 'yuechu',
	'CAMELLIAEPYUNKE': 'camellia',
	'PEARL': 'pearl',
	'MOONSTONETRGlobal': 'moonstone',
	'PSYCHEEPSTDEE': 'psyche',
	'UNICORNDEMO': 'unicorn',
	"AMETHYSTTRGlobal":"amethyst",
	"amethyst_tr_global":"amethyst",
	'ZIYIDEMO': 'ziyi',
	'REDWOODIDGlobal': 'redwood',
	'SWEETK6ATRGlobal': 'sweet_k6a',
	'SEATWGlobal': 'sea',
	'FIREGlobal': 'fire',
	'FIREEEAGlobal': 'fire',
	'FIRERUGlobal': 'fire',
	'RUBENSEPYX': 'rubens',
	'PISSARROEPYUNKE': 'pissarro',
	'CAMELLIAEPYX': 'camellia',
	'SOCRATESEPSTDEE': 'socrates',
	'NUWAEPSDLYBJCG': 'nuwa',
	'SKY': 'sky',
	'SKYINGlobal': 'sky',
	'ENUMAEPSTDEE': 'enuma',
	'RUBYKRGlobal': 'ruby',
	'SWEETK6AIDGlobal': 'sweet_k6a',
	'WATERRUGlobal': 'water',
	'FROSTTRGlobal': 'frost',
	'UNICORNEPSTDEE': 'unicorn',
	'COROTDEMO': 'corot',
	'COROT': 'corot',
	'YUDI': 'yudi',
	'YUDIDEMO': 'yudi',
	'YUNLUOEPSTDEE': 'yunluo',
	'BABYLON': 'babylon',
	'BABYLONDEMO': 'babylon',
	'XUNTWGlobal': 'xun',
	'XUNGlobal': 'xun',
	'XUNEEAGlobal': 'xun',
	'SKYTWGlobal': 'sky',
	'zircon': 'zircon',
	'zircon_demo': 'zircon',
	'gold': 'gold',
	'sapphiren': 'sapphiren',
	'sapphire': 'sapphire',
	'aurora': 'aurora',
	'manet': 'manet',
	'vermeer': 'vermeer',
	'aristotle_tw_global': 'aristotle',
	'aristotle_global': 'aristotle',
	'aristotle_eea_global': 'aristotle',
	'aristotle_id_global': 'aristotle',
	'aristotle_tr_global': 'aristotle',
	'corot': 'corot',
	'corot_demo': 'corot',
	'corot_tw_global': 'corot',
	'corot_global': 'corot',
	'corot_eea_global': 'corot',
	'corot_ru_global': 'corot',
	'corot_tr_global': 'corot',
	'river': 'river',
	'xun': 'xun',
	'xun_demo': 'xun',
	"XUNDEMO": "xun",
	'xun_tw_global': 'xun',
	'xun_global': 'xun',
	'xun_eea_global': 'xun',
	'xun_id_global': 'xun',
	'babylon': 'babylon',
	'babylon_demo': 'babylon',
	'fire_global': 'fire',
	'fire_eea_global': 'fire',
	'fire_ru_global': 'fire',
	'fire_in_global': 'fire',
	'fire_id_global': 'fire',
	'fire_tr_global': 'fire',
	'sky': 'sky',
	'sky_ep_stdee': 'sky',
	'sky_tw_global': 'sky',
	'sky_global': 'sky',
	'sky_eea_global': 'sky',
	'sky_in_global': 'sky',
	'heat': 'heat',
	'garnet': 'garnet',
	'garnet_demo': 'garnet',
	'houji': 'houji',
	'shennong': 'shennong',
	'pipa_pre_gpp': 'pipa',
	'pipa': 'pipa',
	'pipa_demo': 'pipa',
	'pipa_tw_global': 'pipa',
	'pipa_global': 'pipa',
	'pipa_eea_global': 'pipa',
	'pipa_ru_global': 'pipa',
	'pipa_in_global': 'pipa',
	'pipa_id_global': 'pipa',
	'pipa_tr_global': 'pipa',
	'yudi': 'yudi',
	'yudi_demo': 'yudi',
	'yuechu': 'yuechu',
	'pearl': 'pearl',
	'ishtar': 'ishtar',
	'ishtar_demo': 'ishtar',
	'ishtar_ep_stdee': 'ishtar',
	'ishtar_tw_global': 'ishtar',
	'ishtar_global': 'ishtar',
	'ishtar_eea_global': 'ishtar',
	'ishtar_ru_global': 'ishtar',
	'sweet_k6a_global': 'sweet_k6a',
	'sweet_k6a_eea_global': 'sweet_k6a',
	'sweet_k6a_ru_global': 'sweet_k6a',
	'sweet_k6a_id_global': 'sweet_k6a',
	'sweet_k6a_tr_global': 'sweet_k6a',
	'liuqin': 'liuqin',
	'liuqin_demo': 'liuqin',
	'liuqin_ep_stdee': 'liuqin',
	'marble': 'marble',
	'marble_demo': 'marble',
	'marble_ep_stdee': 'marble',
	'marble_tw_global': 'marble',
	'marble_global': 'marble',
	'marble_eea_global': 'marble',
	'marble_ru_global': 'marble',
	'marble_in_global': 'marble',
	'marble_id_global': 'marble',
	'marble_tr_global': 'marble',
	'water_tw_global': 'water',
	'water_global': 'water',
	'water_eea_global': 'water',
	'water_eea_sf_global': 'water',
	'water_eea_hg_global': 'water',
	'water_eea_by_global': 'water',
	'water_ru_global': 'water',
	'water_in_global': 'water',
	'water_id_global': 'water',
	'water_cl_en_global': 'water',
	'water_mx_tc_global': 'water',
	'water_mx_at_global': 'water',
	'water_lm_cr_global': 'water',
	'water_za_vc_global': 'water',
	'water_za_mt_global': 'water',
	'tapas_global': 'tapas',
	'tapas_in_global': 'tapas',
	'tapas_tr_global': 'tapas',
	'topaz_global': 'topaz',
	'topaz_eea_global': 'topaz',
	'topaz_ru_global': 'topaz',
	'topaz_id_global': 'topaz',
	'monet_tw_global': 'monet',
	'monet_global': 'monet',
	'monet_eea_global': 'monet',
	'monet_eea_hg_global': 'monet',
	'monet_eea_or_global': 'monet',
	'monet_eea_tf_global': 'monet',
	'monet_eea_vf_global': 'monet',
	'monet_eea_sf_global': 'monet',
	'monet_eea_ti_global': 'monet',
	'monet_jp_kd_global': 'monet',
	'monet_kr_gu_global': 'monet',
	'monet_kr_kt_global': 'monet',
	'monet_kr_sk_global': 'monet',
	'vangogh': 'vangogh',
	'thyme': 'thyme',
	'thyme_demo': 'thyme',
	'venus': 'venus',
	'venus_tw_global': 'venus',
	'venus_global': 'venus',
	'venus_eea_global': 'venus',
	'venus_eea_hg_global': 'venus',
	'venus_eea_or_global': 'venus',
	'venus_eea_tf_global': 'venus',
	'venus_eea_vf_global': 'venus',
	'venus_eea_sf_global': 'venus',
	'venus_eea_ti_global': 'venus',
	'venus_ru_global': 'venus',
	'venus_id_global': 'venus',
	'venus_tr_global': 'venus',
	'venus_mx_tc_global': 'venus',
	'courbet_global': 'courbet',
	'courbet_eea_global': 'courbet',
	'courbet_ru_global': 'courbet',
	'courbet_in_global': 'courbet',
	'courbet_id_global': 'courbet',
	'courbet_tr_global': 'courbet',
	'courbet_lm_cr_global': 'courbet',
	'courbet_mx_tc_global': 'courbet',
	'star': 'star',
	'star_ep_xy': 'star',
	'star_global': 'star',
	'star_eea_global': 'star',
	'star_eea_or_global': 'star',
	'star_eea_vf_global': 'star',
	'star_in_global': 'star',
	'star_id_global': 'star',
	"organ_in_global": "organ",
	"spring_dc_global": "spring",
	'renoir': 'renoir',
	'renoir_demo': 'renoir',
	'renoir_ep_yy': 'renoir',
	'renoir_tw_global': 'renoir',
	'renoir_global': 'renoir',
	'renoir_eea_global': 'renoir',
	'renoir_eea_hg_global': 'renoir',
	'renoir_eea_or_global': 'renoir',
	'renoir_eea_tf_global': 'renoir',
	'renoir_eea_vf_global': 'renoir',
	'renoir_eea_sf_global': 'renoir',
	'renoir_eea_ti_global': 'renoir',
	'renoir_ru_global': 'renoir',
	'renoir_lm_cr_global': 'renoir',
	'renoir_mx_tc_global': 'renoir',
	'renoir_cl_en_global': 'renoir',
	'renoir_jp_global': 'renoir',
	"annibale_eea_global":"annibale",
	"annibale_global": "annibale",
	"annibale_id_global": "annibale",
	"annibale_tr_global": "annibale",
	"annibale_tw_global": "annibale",
	"annibale_ru_global": "annibale",
	"flute_in_global": "flute",
	"myron_tw_global": "myron",
	"myron_global": "myron",
	"myron_eea_global": "myron",
	'agate_tw_global': 'agate',
	'agate_global': 'agate',
	'agate_eea_global': 'agate',
	'agate_eea_hg_global': 'agate',
	'agate_eea_or_global': 'agate',
	'agate_eea_tf_global': 'agate',
	'agate_eea_by_global': 'agate',
	'agate_eea_vf_global': 'agate',
	'agate_eea_sf_global': 'agate',
	'agate_eea_ti_global': 'agate',
	'agate_ru_global': 'agate',
	'agate_id_global': 'agate',
	'agate_tr_global': 'agate',
	'agate_cl_en_global': 'agate',
	'agate_lm_cr_global': 'agate',
	'agate_mx_at_global': 'agate',
	'vili_tw_global': 'vili',
	'vili_global': 'vili',
	'vili_eea_global': 'vili',
	'vili_eea_or_global': 'vili',
	'vili_eea_tf_global': 'vili',
	'vili_eea_vf_global': 'vili',
	'vili_eea_sf_global': 'vili',
	'vili_ru_global': 'vili',
	'vili_in_global': 'vili',
	'vili_id_global': 'vili',
	'vili_tr_global': 'vili',
	'vili_jp_global': 'vili',
	'vili_cl_en_global': 'vili',
	'vili_mx_at_global': 'vili',
	'vili_lm_cr_global': 'vili',
	'lisa': 'lisa',
	'lisa_tw_global': 'lisa',
	'lisa_global': 'lisa',
	'lisa_eea_global': 'lisa',
	'lisa_eea_hg_global': 'lisa',
	'lisa_eea_or_global': 'lisa',
	'lisa_eea_tf_global': 'lisa',
	'lisa_eea_by_global': 'lisa',
	'lisa_eea_vf_global': 'lisa',
	'lisa_eea_sf_global': 'lisa',
	'lisa_eea_ti_global': 'lisa',
	'lisa_ru_global': 'lisa',
	'lisa_in_global': 'lisa',
	'lisa_tr_global': 'lisa',
	'lisa_cl_en_global': 'lisa',
	'lisa_mx_tc_global': 'lisa',
	'lisa_mx_at_global': 'lisa',
	'lisa_lm_cr_global': 'lisa',
	'pissarro_in_fk_global': 'pissarroin',
	'cupid': 'cupid',
	'cupid_ep_xy': 'cupid',
	'cupid_tw_global': 'cupid',
	'cupid_global': 'cupid',
	'cupid_eea_global': 'cupid',
	'cupid_ru_global': 'cupid',
	'cupid_id_global': 'cupid',
	'cupid_tr_global': 'cupid',
	'cupid_lm_cr_global': 'cupid',
	'cupid_mx_at_global': 'cupid',
	'zeus': 'zeus',
	'zeus_ep_xy': 'zeus',
	'zeus_ep_stdee': 'zeus',
	'zeus_tw_global': 'zeus',
	'zeus_global': 'zeus',
	'zeus_eea_global': 'zeus',
	'zeus_ru_global': 'zeus',
	'zeus_in_global': 'zeus',
	'zeus_id_global': 'zeus',
	'zeus_tr_global': 'zeus',
	"uke_demo": "uke",
	"muyu_demo": "muyu",
	"dada_demo": "dada",
	"haotian_demo": "haotian",
	'psyche': 'psyche',
	'psyche_ep_stdee': 'psyche',
	'psyche_tw_global': 'psyche',
	'psyche_global': 'psyche',
	'psyche_eea_global': 'psyche',
	'psyche_ru_global': 'psyche',
	'daumier': 'daumier',
	'mayfly': 'mayfly',
	'mayfly_demo': 'mayfly',
	'unicorn': 'unicorn',
	'unicorn_demo': 'unicorn',
	'unicorn_ep_stdee': 'unicorn',
	'thor': 'thor',
	'thor_demo': 'thor',
	'taoyao_tw_global': 'taoyao',
	'taoyao_global': 'taoyao',
	'taoyao_eea_global': 'taoyao',
	'taoyao_ru_global': 'taoyao',
	'taoyao_id_global': 'taoyao',
	'taoyao_tr_global': 'taoyao',
	'taoyao_lm_cr_global': 'taoyao',
	'taoyao_cl_en_global': 'taoyao',
	'plato_pre_gpp_global': 'plato',
	'plato_tw_global': 'plato',
	'plato_global': 'plato',
	'plato_eea_global': 'plato',
	'plato_ru_global': 'plato',
	'plato_id_global': 'plato',
	'plato_tr_global': 'plato',
	'plato_cl_en_global': 'plato',
	'plato_lm_cr_global': 'plato',
	'fuxi_pre_gpp': 'fuxi',
	'fuxi': 'fuxi',
	'fuxi_demo': 'fuxi',
	'fuxi_ep_stdee': 'fuxi',
	'fuxi_tw_global': 'fuxi',
	'fuxi_global': 'fuxi',
	'fuxi_eea_global': 'fuxi',
	'fuxi_ru_global': 'fuxi',
	'fuxi_tr_global': 'fuxi',
	'nuwa_pre_gpp': 'nuwa',
	'nuwa': 'nuwa',
	'nuwa_demo': 'nuwa',
	'nuwa_ep_stdee': 'nuwa',
	'nuwa_ep_sdlybjcg': 'nuwa',
	'nuwa_tw_global': 'nuwa',
	'nuwa_global': 'nuwa',
	'nuwa_eea_global': 'nuwa',
	'nuwa_ru_global': 'nuwa',
	'nuwa_in_global': 'nuwa',
	'nuwa_tr_global': 'nuwa',
	'toco_global': 'toco',
	'toco_eea_global': 'toco',
	'toco_eea_or_global': 'toco',
	'toco_eea_tf_global': 'toco',
	'toco_eea_vf_global': 'toco',
	'toco_ru_global': 'toco',
	'toco_tr_global': 'toco',
	'cetus': 'cetus',
	'odin': 'odin',
	'odin_demo': 'odin',
	'zizhan': 'zizhan',
	'zizhan_demo': 'zizhan',
	'nabu': 'nabu',
	'nabu_demo': 'nabu',
	'nabu_ep_stdee': 'nabu',
	'nabu_ep_litee': 'nabu',
	'nabu_tw_global': 'nabu',
	'nabu_global': 'nabu',
	'nabu_eea_global': 'nabu',
	'nabu_ru_global': 'nabu',
	'nabu_in_global': 'nabu',
	'nabu_tr_global': 'nabu',
	'elish': 'elish',
	'elish_ep_stdee': 'elish',
	'enuma': 'enuma',
	'enuma_demo': 'enuma',
	'enuma_ep_stdee': 'enuma',
	'enuma_ep_tbkj': 'enuma',
	'dagu': 'dagu',
	'dagu_demo': 'dagu',
	'mona': 'mona',
	'mona_demo': 'mona',
	'zijin': 'zijin',
	'ziyi': 'ziyi',
	'ziyi_demo': 'ziyi',
	'ziyi_tw_global': 'ziyi',
	'ziyi_global': 'ziyi',
	'ziyi_eea_global': 'ziyi',
	'ziyi_ru_global': 'ziyi',
	'ziyi_tr_global': 'ziyi',
	'merlin': 'merlin',
	'merlin_tw_global': 'merlin',
	'merlin_global': 'merlin',
	'merlin_eea_global': 'merlin',
	'merlin_eea_hg_global': 'merlin',
	'merlin_eea_or_global': 'merlin',
	'merlin_eea_tf_global': 'merlin',
	'merlin_eea_vf_global': 'merlin',
	'merlin_eea_sf_global': 'merlin',
	'merlin_eea_ti_global': 'merlin',
	'merlin_ru_global': 'merlin',
	'merlin_in_global': 'merlin',
	'merlin_id_global': 'merlin',
	'merlin_tr_global': 'merlin',
	'merlin_cl_en_global': 'merlin',
	'merlin_mx_tc_global': 'merlin',
	'merlin_mx_at_global': 'merlin',
	'merlin_lm_cr_global': 'merlin',
	"TANZANITEEEAGlobal":"tanzanite",
	"tanzanite_eea_global":"tanzanite",
	"TANZANITETRGlobal":"tanzanite",
	"tanzanite_tr_global":"tanzanite",
	'lancelot': 'lancelot',
	"MALACHITETRGlobal":"malachite",
	"malachite_tr_global":"malachite",
	"beryl_id_global":"beryl",
	"BERYLIDGlobal":"beryl",
	"BERYLTRGlobal":"beryl",
	"beryl_tr_global":"beryl",
	'lancelot_global': 'lancelot',
	'lancelot_eea_global': 'lancelot',
	'lancelot_eea_hg_global': 'lancelot',
	'lancelot_eea_or_global': 'lancelot',
	'lancelot_eea_tf_global': 'lancelot',
	'lancelot_eea_vf_global': 'lancelot',
	'lancelot_eea_sf_global': 'lancelot',
	'lancelot_ru_global': 'lancelot',
	'lancelot_in_global': 'lancelot',
	'lancelot_id_global': 'lancelot',
	'lancelot_tr_global': 'lancelot',
	'lancelot_cl_en_global': 'lancelot',
	'lancelot_mx_tc_global': 'lancelot',
	'lancelot_mx_at_global': 'lancelot',
	'lancelot_lm_cr_global': 'lancelot',
	'dandelion': 'dandelion',
	'dandelion_global': 'dandelion',
	'dandelion_eea_global': 'dandelion',
	'dandelion_eea_tf_global': 'dandelion',
	'dandelion_eea_vf_global': 'dandelion',
	'dandelion_eea_sf_global': 'dandelion',
	'dandelion_eea_ti_global': 'dandelion',
	'dandelion_ru_global': 'dandelion',
	'dandelion_in_global': 'dandelion',
	'dandelion_id_global': 'dandelion',
	'dandelion_tr_global': 'dandelion',
	'dandelion_mx_tc_global': 'dandelion',
	'dandelion_mx_at_global': 'dandelion',
	'dandelion_lm_cr_global': 'dandelion',
	'dandelion_za_mt_global': 'dandelion',
	'angelica_global': 'angelica',
	'angelica_eea_global': 'angelica',
	'angelicain_in_global': 'angelica',
	'angelica_id_global': 'angelica',
	'angelica_tr_global': 'angelica',
	'angelica_mx_tc_global': 'angelica',
	'angelica_mx_at_global': 'angelica',
	'angelica_lm_cr_global': 'angelica',
	'angelican_global': 'angelican',
	'angelican_eea_global': 'angelican',
	'angelican_eea_or_global': 'angelican',
	'angelican_ru_global': 'angelican',
	'cattail_in_global': 'cattail',
	'selene': 'selene',
	'selene_tw_global': 'selene',
	'selene_global': 'selene',
	'selene_eea_global': 'selene',
	'selene_eea_hg_global': 'selene',
	'selene_eea_or_global': 'selene',
	'selene_eea_tf_global': 'selene',
	'selene_eea_by_global': 'selene',
	'selene_eea_vf_global': 'selene',
	'selene_eea_sf_global': 'selene',
	'selene_ru_global': 'selene',
	'selene_in_global': 'selene',
	'selene_id_global': 'selene',
	'selene_tr_global': 'selene',
	'selene_mx_at_global': 'selene',
	'selene_lm_cr_global': 'selene',
	'selene_za_vc_global': 'selene',
	'selene_za_mt_global': 'selene',
	'dandelion_c3l2': 'dandelion_c3l2',
	"charoite_lm_cr_global" : "charoite",
	"piano_id_global": "piano",
	"piano_tw_global": "piano",
	"piano_eea_global": "piano",
	"piano_ru_global": "piano",
	"piano_tr_global": "piano",
	"piano_global": "piano",
	"yupei_global": "yupei",
	"yupei_eea_global": "yupei",
	"yupei_ru_global": "yupei",
	"arctic_ru_global": "arctic",
	"yupei_id_global": "yupei",
	"yupei_in_global": "yupei",
	"yupei_tw_global": "yupei",
	"yupei_tr_global": "yupei",
	'dandelion_c3l2_tw_global': 'dandelion_c3l2',
	'dandelion_c3l2_global': 'dandelion_c3l2',
	'dandelion_c3l2_eea_global': 'dandelion_c3l2',
	'dandelion_c3l2_eea_by_global': 'dandelion_c3l2',
	'dandelion_c3l2_eea_sf_global': 'dandelion_c3l2',
	'dandelion_c3l2_ru_global': 'dandelion_c3l2',
	'dandelion_c3l2_in_global': 'dandelion_c3l2',
	'dandelion_c3l2_id_global': 'dandelion_c3l2',
	'dandelion_c3l2_cl_en_global': 'dandelion_c3l2',
	'dandelion_c3l2_mx_at_global': 'dandelion_c3l2',
	'dandelion_c3l2_lm_cr_global': 'dandelion_c3l2',
	'dandelion_c3l2_za_mt_global': 'dandelion_c3l2',
	'fog_tw_global': 'fog',
	'fog_global': 'fog',
	'fog_eea_global': 'fog',
	'fog_eea_hg_global': 'fog',
	'fog_eea_or_global': 'fog',
	'fog_eea_tf_global': 'fog',
	'fog_eea_vf_global': 'fog',
	'fog_eea_sf_global': 'fog',
	'fog_eea_ti_global': 'fog',
	'fog_ru_global': 'fog',
	'fog_in_global': 'fog',
	'fog_id_global': 'fog',
	'fog_tr_global': 'fog',
	'fog_cl_en_global': 'fog',
	'fog_mx_at_global': 'fog',
	'fog_lm_cr_global': 'fog',
	'fog_za_mt_global': 'fog',
	'rock_tw_global': 'rock',
	'rock_global': 'rock',
	'rock_eea_global': 'rock',
	'rock_ru_global': 'rock',
	'rock_in_global': 'rock',
	'rock_id_global': 'rock',
	'rock_tr_global': 'rock',
	'earth': 'earth',
	'earth_ep_stdee': 'earth',
	'earth_tw_global': 'earth',
	'earth_global': 'earth',
	'earth_eea_global': 'earth',
	'earth_eea_hg_global': 'earth',
	'earth_eea_or_global': 'earth',
	'earth_eea_tf_global': 'earth',
	'earth_eea_by_global': 'earth',
	'earth_eea_vf_global': 'earth',
	'earth_eea_sf_global': 'earth',
	'earth_eea_ti_global': 'earth',
	'earth_ru_global': 'earth',
	'earth_in_global': 'earth',
	'earth_id_global': 'earth',
	'earth_tr_global': 'earth',
	'earth_cl_en_global': 'earth',
	'earth_lm_cr_global': 'earth',
	'earth_lm_ms_global': 'earth',
	'earth_mx_at_global': 'earth',
	'earth_gt_tg_global': 'earth',
	'earth_za_mt_global': 'earth',
	'earth_za_vc_global': 'earth',
	'biloba_global': 'biloba',
	'biloba_eea_global': 'biloba',
	'biloba_ru_global': 'biloba',
	'lime': 'lime',
	'lime_demo': 'lime',
	'lime_yunke': 'lime',
	'lime_tl': 'lime',
	'lime_tw_global': 'lime',
	'lime_global': 'lime',
	'lime_eea_global': 'lime',
	'lime_eea_hg_global': 'lime',
	'lime_eea_or_global': 'lime',
	'lime_eea_tf_global': 'lime',
	'lime_eea_vf_global': 'lime',
	'lime_eea_sf_global': 'lime',
	'lime_eea_ti_global': 'lime',
	'lime_ru_global': 'lime',
	'lime_in_global': 'lime',
	'lime_id_global': 'lime',
	'lime_tr_global': 'lime',
	'lime_mx_tc_global': 'lime',
	'lime_lm_cr_global': 'lime',
	'cannon': 'cannon',
	'cannon_yunke': 'cannon',
	'cannong_tw_global': 'cannon',
	'cannong_global': 'cannon',
	'cannong_eea_global': 'cannon',
	'cannong_eea_or_global': 'cannon',
	'cannong_eea_tf_global': 'cannon',
	'cannong_eea_vf_global': 'cannon',
	'cannong_eea_sf_global': 'cannon',
	'cannong_eea_ti_global': 'cannon',
	'cannong_ru_global': 'cannon',
	'cannong_tr_global': 'cannon',
	'cannong_lm_cr_global': 'cannon',
	'gauguin': 'gauguin',
	'gauguin_tw_global': 'gauguin',
	'gauguin_global': 'gauguin',
	'gauguin_eea_global': 'gauguin',
	'gauguin_eea_hg_global': 'gauguin',
	'gauguin_eea_or_global': 'gauguin',
	'gauguin_eea_tf_global': 'gauguin',
	'gauguin_eea_vf_global': 'gauguin',
	'gauguin_eea_sf_global': 'gauguin',
	'gauguin_eea_ti_global': 'gauguin',
	'gauguin_in_global': 'gauguin',
	'gauguin_tr_global': 'gauguin',
	'joyeuse_tw_global': 'joyeuse',
	'joyeuse_global': 'joyeuse',
	'joyeuse_eea_global': 'joyeuse',
	'joyeuse_eea_or_global': 'joyeuse',
	'joyeuse_eea_tf_global': 'joyeuse',
	'joyeuse_eea_vf_global': 'joyeuse',
	'joyeuse_eea_sf_global': 'joyeuse',
	'joyeuse_ru_global': 'joyeuse',
	'joyeuse_id_global': 'joyeuse',
	'joyeuse_tr_global': 'joyeuse',
	'joyeuse_cl_en_global': 'joyeuse',
	'joyeuse_lm_cr_global': 'joyeuse',
	'excalibur_in_global': 'excalibur',
	'curtana_global': 'curtana',
	'curtana_eea_global': 'curtana',
	'curtana_ru_global': 'curtana',
	'curtana_in_global': 'curtana',
	'curtana_tr_global': 'curtana',
	'curtana_mx_at_global': 'curtana',
	'mojito_global': 'mojito',
	'mojito_eea_global': 'mojito',
	'mojito_ru_global': 'mojito',
	'mojito_in_global': 'mojito',
	'mojito_id_global': 'mojito',
	'mojito_tr_global': 'mojito',
	'curtana_in_rf_global': 'curtana_in_rf',
	'sweet_tw_global': 'sweet',
	'sweet_global': 'sweet',
	'sweet_eea_global': 'sweet',
	'sweet_eea_hg_global': 'sweet',
	'sweet_eea_or_global': 'sweet',
	'sweet_eea_tf_global': 'sweet',
	'sweet_eea_vf_global': 'sweet',
	'sweet_eea_sf_global': 'sweet',
	'sweet_eea_ti_global': 'sweet',
	'sweet_ru_global': 'sweet',
	'sweetin_in_global': 'sweet',
	'sweet_id_global': 'sweet',
	'sweet_tr_global': 'sweet',
	'sweet_cl_en_global': 'sweet',
	'sweet_mx_tc_global': 'sweet',
	'sweet_mx_at_global': 'sweet',
	'sweet_lm_cr_global': 'sweet',
	'sweet_za_vc_global': 'sweet',
	'camellia': 'camellia',
	'camellia_ep_stdee': 'camellia',
	'camellia_ep_yunke': 'camellia',
	'camellia_ep_yx': 'camellia',
	'camellian_tw_global': 'camellia',
	'camellian_global': 'camellia',
	'camellian_eea_global': 'camellia',
	'camellian_eea_hg_global': 'camellia',
	'camellian_eea_or_global': 'camellia',
	'camellian_eea_tf_global': 'camellia',
	'camellian_eea_vf_global': 'camellia',
	'camellian_eea_sf_global': 'camellia',
	'camellian_eea_ti_global': 'camellia',
	'camellian_ru_global': 'camellia',
	'camellia_in_global': 'camellia',
	'camellian_id_global': 'camellia',
	'camellian_tr_global': 'camellia',
	'camellian_th_as_global': 'camellia',
	'camellian_cl_en_global': 'camellia',
	'camellian_lm_cr_global': 'camellia',
	'camellian_mx_at_global': 'camellia',
	'chopin': 'chopin',
	'chopin_demo': 'chopin',
	'chopin_ep_kywl': 'chopin',
	'chopin_global': 'chopin',
	'chopin_id_global_': 'chopin',
	'chopin_tr_global': 'chopin',
	'rosemary_tw_global': 'rosemary',
	'rosemary_global': 'rosemary',
	'rosemary_eea_global': 'rosemary',
	'rosemary_eea_or_global': 'rosemary',
	'rosemary_eea_tf_global': 'rosemary',
	'rosemary_eea_vf_global': 'rosemary',
	'rosemary_eea_sf_global': 'rosemary',
	'rosemary_ru_global': 'rosemary',
	'rosemary_in_global': 'rosemary',
	'rosemary_id_global': 'rosemary',
	'rosemary_tr_global': 'rosemary',
	'rosemary_cl_en_global': 'rosemary',
	'rosemary_mx_tc_global': 'rosemary',
	'rosemary_mx_at_global': 'rosemary',
	'rosemary_lm_cr_global': 'rosemary',
	'rosemary_za_vc_global': 'rosemary',
	'rosemary_za_mt_global': 'rosemary',
	'lilac_jp_global': 'lilac',
	'lilac_jp_sb_global': 'lilac',
	'evergo': 'evergo',
	'evergo_ep_yunke': 'evergo',
	'evergo_ep_cqrcb': 'evergo',
	'evergo_ep_ec': 'evergo',
	'evergo_ep_stdee': 'evergo',
	'evergo_ep_sxht': 'evergo',
	'evergo_ep_yfan': 'evergo',
	'evergo_ep_yx': 'evergo',
	'evergo_in_global': 'evergo',
	'pissarro': 'pissarro',
	'pissarro_demo': 'pissarro',
	'pissarro_ep_yunke': 'pissarro',
	'pissarro_tw_global': 'pissarro',
	'pissarro_global': 'pissarro',
	'pissarro_eea_global': 'pissarro',
	'pissarro_ru_global': 'pissarro',
	'pissarro_in_global': 'pissarro',
	'pissarro_tr_global': 'pissarro',
	'spes_global': 'spes',
	'spes_in_global': 'spes',
	'spes_tr_global': 'spes',
	'spes_cl_en_global': 'spes',
	'spes_mx_at_global': 'spes',
	'spes_lm_cr_global': 'spes',
	'spes_lm_ms_global': 'spes',
	'spesn_global': 'spesn',
	"spring_tw_global": "spring",
	'spesn_eea_global': 'spesn',
	"koto_id_global": "koto",
	"spring_tr_global": "spring",
	"charoite_global": "charoite",
	"charoite_eea_global": "charoite",
	"charoite_ru_global": "charoite",
	"charoite_tr_global": "charoite",
	"kunzite_in_global": "kunzite",
	"flourite_eea_global": "flourite",
	"kunzite_global": "kunzite",
	"kunzite_tw_global": "kunzite",
	"kunzite_eea_global": "kunzite",
	"kunzite_ru_global": "kunzite",
	"kunzite_id_global": "kunzite",
	"flourite_tw_global": "flourite",
	"flourite_global": "flourite",
	"flourite_ru_global": "flourite",
	"flourite_tr_global": "flourite",
	"charoite_dc_global": "charoite",
	"flourite_lm_cr_global": "flourite",
	"flourite_id_global": "flourite",
	"spring_jp_global": "spring",
	"lapis_lm_cr_global": "lapis",
	"spinel_lm_cr_global": "spinel",
	"spinel_tw_global": "spinel",
	"spinel_global": "spinel",
	"spinel_dc_global": "spinel",
	"spinel_eea_global": "spinel",
	"spinel_ru_global": "spinel",
	"spinel_id_global": "spinel",
	"spinel_tr_global": "spinel",
	"lapis_global": "lapis",
	"lapis_id_global": "lapis",
	"lapis_tw_global": "lapis",
	"lapis_eea_global": "lapis",
	"lapis_ru_global": "lapis",
	"lapis_jp_global": "lapis",
	"lapis_in_global": "lapis",
	"lapis_tr_global": "lapis",
	"lapis_dc_global": "lapis",
	"kunzite_dc_global": "kunzite",
	"flourite_dc_global": "flourite",
	"kunzite_lm_cr_global": "kunzite",
	'spesn_eea_hg_global': 'spesn',
	'spesn_eea_or_global': 'spesn',
	'spesn_eea_tf_global': 'spesn',
	'spesn_eea_by_global': 'spesn',
	'spesn_eea_vf_global': 'spesn',
	'spesn_eea_sf_global': 'spesn',
	'spesn_eea_ti_global': 'spesn',
	'spesn_ru_global': 'spesn',
	"nezha":"nezha",
	"nezha_demo":"nezha",
	'spesn_id_global': 'spesn',
	'spesn_za_mt_global': 'spesn',
	'veux': 'veux',
	'veux_ep_stdee': 'veux',
	'veux_tw_global': 'veux',
	'veux_global': 'veux',
	'veux_eea_global': 'veux',
	'veux_eea_hg_global': 'veux',
	'veux_eea_or_global': 'veux',
	'veux_eea_tf_global': 'veux',
	'veux_eea_by_global': 'veux',
	'veux_eea_vf_global': 'veux',
	'veux_eea_sf_global': 'veux',
	'veux_eea_ti_global': 'veux',
	'veux_ru_global': 'veux',
	'veux_in_global': 'veux',
	'veux_id_global': 'veux',
	'veux_tr_global': 'veux',
	'veux_jp_global': 'veux',
	'veux_cl_en_global': 'veux',
	'veux_lm_cr_global': 'veux',
	'veux_mx_at_global': 'veux',
	'fleur_tw_global': 'fleur',
	'fleur_global': 'fleur',
	'fleur_eea_global': 'fleur',
	'fleur_eea_or_global': 'fleur',
	'fleur_eea_by_global': 'fleur',
	'fleur_eea_sf_global': 'fleur',
	'fleur_ru_global': 'fleur',
	'fleur_in_global': 'fleur',
	'fleur_id_global': 'fleur',
	'fleur_tr_global': 'fleur',
	'fleur_cl_en_global': 'fleur',
	'fleur_lm_cr_global': 'fleur',
	'fleur_mx_at_global': 'fleur',
	'fleur_lm_ms_global': 'fleur',
	'viva_tw_global': 'viva',
	'viva_global': 'viva',
	'viva_eea_global': 'viva',
	'viva_ru_global': 'viva',
	'viva_id_global': 'viva',
	'viva_tr_global': 'viva',
	'viva_lm_cr_global': 'viva',
	'viva_lm_ms_global': 'viva',
	'viva_za_mt_global': 'viva',
	'vida_in_global': 'vida',
	'light': 'light',
	'light_ep_stdce': 'light',
	'light_ep_xy': 'light',
	'light_ep_xdja': 'light',
	'light_ep_stdee': 'light',
	'light_tw_global': 'light',
	'light_global': 'light',
	'light_eea_global': 'light',
	'light_eea_hg_global': 'light',
	'light_eea_or_global': 'light',
	'light_eea_tf_global': 'light',
	'light_eea_by_global': 'light',
	'light_eea_vf_global': 'light',
	'light_eea_sf_global': 'light',
	'light_eea_ti_global': 'light',
	'light_ru_global': 'light',
	'light_in_global': 'light',
	'light_id_global': 'light',
	'light_tr_global': 'light',
	'light_th_as_global': 'light',
	'light_cl_en_global': 'light',
	'light_lm_cr_global': 'light',
	'lightcm': 'lightcm',
	'lightcm_ep_stdee': 'lightcm',
	'opal_tw_global': 'opal',
	'opal_global': 'opal',
	'opal_eea_global': 'opal',
	'opal_eea_hg_global': 'opal',
	'opal_eea_or_global': 'opal',
	'opal_eea_tf_global': 'opal',
	'opal_eea_by_global': 'opal',
	'opal_eea_vf_global': 'opal',
	'opal_eea_sf_global': 'opal',
	'opal_ru_global': 'opal',
	'opal_cl_en_global': 'opal',
	'opal_mx_at_global': 'opal',
	'opal_lm_cr_global': 'opal',
	'xaga': 'xaga',
	'xaga_tw_global': 'xaga',
	'xaga_global': 'xaga',
	'xaga_eea_global': 'xaga',
	'xaga_ru_global': 'xaga',
	'xaga_in_global': 'xaga',
	'xaga_tr_global': 'xaga',
	'sunstone': 'sunstone',
	'sunstone_demo': 'sunstone',
	'sunstone_ep_stdee': 'sunstone',
	'sunstone_ep_tkgwdl': 'sunstone',
	'sunstone_tw_global': 'sunstone',
	'sunstone_global': 'sunstone',
	'sunstone_eea_global': 'sunstone',
	'sunstone_in_global': 'sunstone',
	'ruby': 'ruby',
	'ruby_demo': 'ruby',
	'ruby_ep_stdee': 'ruby',
	'ruby_tw_global': 'ruby',
	'ruby_global': 'ruby',
	'ruby_eea_global': 'ruby',
	'ruby_ru_global': 'ruby',
	'ruby_in_global': 'ruby',
	'ruby_id_global': 'ruby',
	'ruby_kr_global': 'ruby',
	'ruby_tr_global': 'ruby',
	'ruby_cl_en_global': 'ruby',
	'ruby_lm_cr_global': 'ruby',
	'ruby_mx_at_global': 'ruby',
	'ruby_lm_ms_global': 'ruby',
	'redwood': 'redwood',
	'redwood_tw_global': 'redwood',
	'redwood_global': 'redwood',
	'redwood_eea_global': 'redwood',
	'redwood_ru_global': 'redwood',
	'redwood_in_global': 'redwood',
	'redwood_id_global': 'redwood',
	'redwood_tr_global': 'redwood',
	'apollo': 'apollo',
	'apollo_tw_global': 'apollo',
	'apollo_global': 'apollo',
	'apollo_eea_global': 'apollo',
	'apollo_eea_hg_global': 'apollo',
	'apollo_eea_or_global': 'apollo',
	'apollo_eea_tf_global': 'apollo',
	'apollo_eea_vf_global': 'apollo',
	'apollo_eea_sf_global': 'apollo',
	'apollo_eea_ti_global': 'apollo',
	'apollo_ru_global': 'apollo',
	'apollo_in_global': 'apollo',
	'apollo_id_global': 'apollo',
	'apollo_tr_global': 'apollo',
	'apollo_cl_en_global': 'apollo',
	'apollo_mx_tc_global': 'apollo',
	'apollo_lm_cr_global': 'apollo',
	'alioth': 'alioth',
	'alioth_demo': 'alioth',
	'alioth_ep_yunke': 'alioth',
	'alioth_tw_global': 'alioth',
	'alioth_global': 'alioth',
	'alioth_eea_global': 'alioth',
	'andromeda': 'andromeda',
	'andromeda_global': 'andromeda',
	'andromeda_eea_global': 'andromeda',
	'andromeda_eea_vf_global': 'andromeda',
	'apollo_pre': 'apollo',
	'aqua': 'aqua',
	'aries_alpha': 'aries',
	'aries_beta': 'aries',
	'aries': 'aries',
	'MiTwo': 'aries',
	'MI2': 'aries',
	'aries_global': 'aries',
	'armani': 'armani',
	'armani_global': 'armani',
	'atom': 'atom',
	'atom_pre': 'atom',
	'begonia': 'begonia',
	'begonia_global': 'begonia',
	'begonia_eea_global': 'begonia',
	'begonia_ru_global': 'begonia',
	'begoniain_in_global': 'begonia',
	'begonia_id_global': 'begonia',
	'begonia_mx_tc_global': 'begonia',
	'begonia_lm_cr_global': 'begonia',
	'beryllium_global': 'beryllium',
	'beryllium_ru_global': 'beryllium',
	'bomb': 'bomb',
	'bomb_pre': 'bomb',
	'cactus': 'cactus',
	'cactus_global': 'cactus',
	'cactus_ru_global': 'cactus',
	'cancro_lte_ct_alpha': 'cancro_lte_ct',
	'cancro_lte_ct': 'cancro_lte_ct',
	'cancro_alpha': 'cancro',
	'cancro': 'cancro',
	'MI3-WCDMA': 'cancro',
	'cancro_chinaunicom': 'cancro',
	'cancro_global': 'cancro',
	'cappu': 'cappu',
	'capricorn': 'capricorn',
	'capricorn_global': 'capricorn',
	'cepheus': 'cepheus',
	'cepheus_global': 'cepheus',
	'cepheus_eea_global': 'cepheus',
	'cepheus_eea_or_global': 'cepheus',
	'cepheus_eea_vf_global': 'cepheus',
	'cepheus_ru_global': 'cepheus',
	'cepheus_lm_cr_global': 'cepheus',
	'cepheus_eea_hg_global': 'cepheus',
	'cepheus_mx_tc_global': 'cepheus',
	'cereus': 'cereus',
	'cereus_global': 'cereus',
	'cereus_eea_sf_global': 'cereus',
	'cereus_ru_global': 'cereus',
	'chiron': 'chiron',
	'chiron_global': 'chiron',
	'clover': 'clover',
	'crux': 'crux',
	'daisy_global': 'daisy',
	'davinci': 'davinci',
	'davinci_global': 'davinci',
	'davinci_eea_global': 'davinci',
	'davinci_ru_global': 'davinci',
	'davinciin_in_global': 'davinci',
	'dior': 'dior',
	'dior_global': 'dior',
	'dipper': 'dipper',
	'dipper_global': 'dipper',
	'dipper_ru_global': 'dipper',
	'equuleus': 'equuleus',
	'equuleus_global': 'equuleus',
	'equuleus_ru_global': 'equuleus',
	'ferrari': 'ferrari',
	'ferrari_global': 'ferrari',
	'gemini_alpha': 'gemini',
	'gemini': 'gemini',
	'gemini_global': 'gemini',
	'ginkgo': 'ginkgo',
	'ginkgo_global': 'ginkgo',
	'ginkgo_eea_global': 'ginkgo',
	'ginkgo_ru_global': 'ginkgo',
	'ginkgo_in_global': 'ginkgo',
	'ginkgo_id_global': 'ginkgo',
	'ginkgo_mx_tc_global': 'ginkgo',
	'gram_in_global': 'gram',
	'grus': 'grus',
	"chagall": "chagall",
	"chagall_demo": "chagall",
	"warhol": "warhol",
	"warhol_demo": "warhol",
	"nezha_dpp": "nezha",
	"pudding_dpp": "pudding",
	"pudding_dpp_global": "pudding",
	"nezha_dpp_global": "nezha",
	"klimt_dpp_global": "klimt",
	"pond": "pond",
	"warsaw": "warsaw",
	"warsaw_demo": "warsaw",
	"arctic_tr_global": "arctic",
	'grus_global': 'grus',
	'grus_eea_global': 'grus',
	'grus_eea_or_global': 'grus',
	'grus_ru_global': 'grus',
	'gucci': 'gucci',
	'gucci_global': 'gucci',
	'helium': 'helium',
	'helium_global': 'helium',
	'hennessy': 'hennessy',
	'hermes': 'hermes',
	'hermes_global': 'hermes',
	'wt98007': 'HM2013023',
	'wt96007': 'HM2014501',
	'hydrogen': 'hydrogen',
	'hydrogen_global': 'hydrogen',
	'ido_xhdpi': 'ido_xhdpi',
	'ido_xhdpi_global': 'ido_xhdpi',
	'jasmine_global': 'jasmine',
	'jason': 'jason',
	'jason_global': 'jason',
	'kate_global': 'kate',
	'kenzo': 'kenzo',
	'kenzo_global': 'kenzo',
	'land': 'land',
	"TANZANITEIDGlobal":"tanzanite",
	"tanzanite_id_global":"tanzanite",
	"TANZANITELMCRGlobal" : "tanzanite",
	"tanzanite_lm_cr_global" : "tanzanite",
	"BERYLLMCRGlobal" : "beryl",
	"beryl_lm_cr_global" : "beryl",
	"AMETHYSTLMCRGlobal" : "amethyst",
	"amethyst_lm_cr_global" : "amethyst",
	'land_global': 'land',
	'latte': 'latte',
	'laurel_sprout_global': 'laurel_sprout',
	'laurel_sprout_eea_global': 'laurel_sprout',
	'laurel_sprout_mx_tc_global': 'laurel_sprout',
	'RENOIRDEMO':'renoir',
	'laurus': 'laurus',
	'lavender': 'lavender',
	'lavender_global': 'lavender',
	'lavender_eea_global': 'lavender',
	'lavender_ru_global': 'lavender',
	'lavender_in_global': 'lavender',
	'lavender_mx_tc_global': 'lavender',
	'lcsh92_wet_jb9': 'lcsh92_wet_jb9',
	'lcsh92_wet_jb9_global': 'lcsh92_wet_jb9',
	'lcsh92_wet_xm_td': 'lcsh92_wet_xm_td',
	'leo': 'leo',
	'libra': 'libra',
	'lithium': 'lithium',
	'lithium_global': 'lithium',
	'lmi_pre': 'lmi',
	'lmi': 'lmi',
	'lmi_global': 'lmi',
	'lmi_eea_global': 'lmi',
	'lmi_ru_global': 'lmi',
	'lmi_id_global': 'lmi',
	'lmi_tr_global': 'lmi',
	'lotus': 'lotus',
	'lotus_global': 'lotus',
	'lotus_ru_global': 'lotus',
	'lte26007': 'lte26007',
	'markw': 'markw',
	'markw_global': 'markw',
	'meri': 'meri',
	'mido': 'mido',
	'mido_global': 'mido',
	'mione_plus': 'mione_plus',
	'MI1': 'mione_plus',
	'Mioneplus': 'mione_plus',
	'MiOne': 'mione_plus',
	'MioneplusCDMA': 'mione_plus',
	'MioneplusCU': 'mione_plus',
	'QDS84': 'mione_plus',
	'QDS81': 'mione_plus',
	'QDR68': 'mione_plus',
	'QDR66': 'mione_plus',
	'QDR65': 'mione_plus',
	'QDQ61': 'mione_plus',
	'QDO53': 'mione_plus',
	'QDN43': 'mione_plus',
	'mocha': 'mocha',
	'mocha_global': 'mocha',
	'natrium': 'natrium',
	'natrium_global': 'natrium',
	'nikel': 'nikel',
	'nikel_global': 'nikel',
	'nitrogen': 'nitrogen',
	'nitrogen_global': 'nitrogen',
	'nitrogen_ru_global': 'nitrogen',
	'olive': 'olive',
	'olive_global': 'olive',
	'olive_eea_global': 'olive',
	'olive_eea_hg_global': 'olive',
	'olive_ru_global': 'olive',
	'olive_in_global': 'olive',
	'olive_id_global': 'olive',
	'olivelite': 'olivelite',
	"serenity_id_global":"serenity",
	"SERENITYIDGlobal":"serenity",
	"taiko_tw_global": "taiko",
	"taiko_global": "taiko",
	"koto_global": "koto",
	"koto_tw_global": "koto",
	"koto_eea_global": "koto",
	"taiko_eea_global": "taiko",
	"taiko_in_global": "taiko",
	'olivelite_global': 'olivelite',
	'olivelite_eea_global': 'olivelite',
	'olivelite_ru_global': 'olivelite',
	'olivelite_in_global': 'olivelite',
	'olivelite_id_global': 'olivelite',
	'olivelite_mx_tc_global': 'olivelite',
	'olivelite_lm_cr_global': 'olivelite',
	'olivewood_in_global': 'olivewood',
	'olivewood_id_global': 'olivewood',
	'omega': 'omega',
	'onc_in_global': 'onc',
	'onclite': 'onclite',
	'onclite_global': 'onclite',
	'onclite_eea_global': 'onclite',
	'onclite_ru_global': 'onclite',
	'onclite_in_global': 'onclite',
	'onclite_mx_tc_global': 'onclite',
	'onclite_lm_cr_global': 'onclite',
	'oxygen': 'oxygen',
	'oxygen_global': 'oxygen',
	'perseus': 'perseus',
	"SERENITYINGlobal":"serenity",
	"serenity_in_global":"serenity",
	"SERENITYGTTGGlobal":"serenity",
	"serenity_gt_tg_global":"serenity",
	"BERYLGTTGGlobal":"beryl",
	"beryl_gt_tg_global":"beryl",
	"SERENITYMXATGlobal":"serenity",
	"serenity_mx_at_global":"serenity",
	"SERENITYLMMSGlobal":"serenity",
	"serenity_lm_ms_global":"serenity",
	'perseus_global': 'perseus',
	'perseus_h3g_global': 'perseus',
	'perseus_ru_global': 'perseus',
	'phoenix_pre': 'phoenix',
	'phoenix': 'phoenix',
	'phoenixin_in_global': 'phoenix',
	'picasso_48m': 'picasso_48m',
	'picasso_48m_pre': 'picasso_48m',
	'picasso_pre': 'picasso',
	'picasso': 'picasso',
	'pine': 'pine',
	'pine_global': 'pine',
	'pine_eea_global': 'pine',
	'pine_eea_or_global': 'pine',
	'pine_eea_tf_global': 'pine',
	'pine_eea_vf_global': 'pine',
	'pine_eea_sf_global': 'pine',
	'pine_ru_global': 'pine',
	'pine_in_global': 'pine',
	'pisces_alpha': 'pisces',
	'pisces': 'pisces',
	'MI3-TD': 'pisces',
	'pisces_chinamobile': 'pisces',
	'platina': 'platina',
	'platina_global': 'platina',
	'platina_ru_global': 'platina',
	'polaris': 'polaris',
	'polaris_global': 'polaris',
	'polaris_ru_global': 'polaris',
	'prada': 'prada',
	'prada_global': 'prada',
	'pyxis': 'pyxis',
	'pyxis_global': 'pyxis',
	'pyxis_eea_global': 'pyxis',
	'pyxis_eea_tf_global': 'pyxis',
	'pyxis_eea_vf_global': 'pyxis',
	'pyxis_eea_sf_global': 'pyxis',
	'pyxis_ru_global': 'pyxis',
	"malachite_tw_global" : "malachite",
	"MALACHITETWGlobal" : "malachite",
	"malachite_global" : "malachite",
	"MALACHITEGlobal" : "malachite",
	"malachite_eea_global" : "malachite",
	"MALACHITEEEAGlobal" : "malachite",
	"rodin_demo" : "rodin",
	"LAKE" : "lake",
	"lake" : "lake",
	"MALACHITEDCGlobal":"malachite",
	"malachite_dc_global":"malachite",
	"tanzanite_dc_global":"tanzanite",
	"TANZANITEDCGlobal":"tanzanite",
	"tanzanite_global":"tanzanite",
	"TANZANITEGlobal":"tanzanite",
	"uke_in_global" : "uke",
	"obsidian_eea_global" : "obsidian",
	"obsidian_global" : "obsidian",
	"obsidian_dc_global" : "obsidian",
	"OBSIDIANGlobal" : "obsidian",
	"OBSIDIANDCGlobal" : "obsidian",
	"OBSIDIANEEAGlobal" : "obsidian",
	"obsidian_ru_global" : "obsidian",
	"obsidian_tr_global" : "obsidian",
	"OBSIDIANRUGlobal" : "obsidian",
	"OBSIDIANTRGlobal" : "obsidian",
	"rodin_in_global":"rodin",
	'raphael': 'raphael',
	'raphael_global': 'raphael',
	'raphael_eea_global': 'raphael',
	'raphael_ru_global': 'raphael',
	'raphaelin_in_global': 'raphael',
	'raphaels': 'raphaels',
	'riva': 'riva',
	'riva_global': 'riva',
	'rolex': 'rolex',
	'rolex_global': 'rolex',
	'rosy': 'rosy',
	'rosy_global': 'rosy',
	'rosy_ru_global': 'rosy',
	'sagit': 'sagit',
	'sagit_global': 'sagit',
	'sakura': 'sakura',
	'sakura_india_global': 'sakura',
	'santoni': 'santoni',
	'santoni_global': 'santoni',
	'scorpio': 'scorpio',
	'scorpio_global': 'scorpio',
	'shiva_in_global': 'shiva',
	'sirius': 'sirius',
	'taurus_beta': 'taurus',
	'taurus': 'taurus',
	'MI2A': 'taurus',
	'MiTwoA': 'taurus',
	'tiare_global': 'tiare',
	'tiare_eea_global': 'tiare',
	'tiare_ru_global': 'tiare',
	'tiare_in_global': 'tiare',
	'tiffany': 'tiffany',
	'tissot': 'tissot',
	'tissot_global': 'tissot',
	'tucana': 'tucana',
	'tucana_global': 'tucana',
	'tucana_eea_global': 'tucana',
	'tucana_eea_hg_global': 'tucana',
	'tucana_eea_or_global': 'tucana',
	'tucana_eea_tf_global': 'tucana',
	'tucana_eea_vf_global': 'tucana',
	'tucana_eea_ti_global': 'tucana',
	'tucana_ru_global': 'tucana',
	'tucana_id_global': 'tucana',
	'tucana_mx_tc_global': 'tucana',
	'tulip_global': 'tulip',
	'tulip_ru_global': 'tulip',
	'ugg': 'ugg',
	'ugg_global': 'ugg',
	'ugglite': 'ugglite',
	'ugglite_global': 'ugglite',
	'ursa': 'ursa',
	'vela': 'vela',
	"BERYLRUGlobal":"beryl",
	"beryl_ru_global":"beryl",
	'venus_pre': 'venus',
	'vince': 'vince',
	'vince_global': 'vince',
	'vince_ru_global': 'vince',
	'violet': 'violet',
	'violet_in_global': 'violet',
	'virgo_lte_ct': 'virgo_lte_ct',
	'virgo_alpha': 'virgo',
	'virgo': 'virgo',
	'virgo_global': 'virgo',
	'wayne': 'wayne',
	'whyred': 'whyred',
	"xuanyuan_in_global":"xuanyuan",
	"emerald_r_eea_global":"emerald_r",
	"EMERALDREEAGlobal":"emerald_r",
	"EMERALDRGlobal":"emerald_r",
	"EMERALDRTRGlobal":"emerald_r",
	"emerald_r_tr_global":"emerald_r",
	"EMERALDRGlobal":"emerald_r",
	"emerald_r_global":"emerald_r",
	"EMERALDRGlobal":"emerald_r",
	"malachite_ru_global":"malachite",
	"MALACHITERUGlobal":"malachite",
	'whyred_global': 'whyred',
	'whyred_ru_global': 'whyred',
	'willow_global': 'willow',
	'willow_eea_global': 'willow',
	'willow_eea_hg_global': 'willow',
	'willow_eea_or_global': 'willow',
	'willow_eea_tf_global': 'willow',
	'willow_eea_vf_global': 'willow',
	'willow_eea_ti_global': 'willow',
	'willow_ru_global': 'willow',
	"miro_tw_global":"miro",
	"miro_global":"miro",
	"miro_eea_global":"miro",
	"miro_ru_global":"miro",
	"steppe": "steppe",
	"miro_id_global":"miro",
	"miro_tr_global":"miro",
	"zorn_tw_global":"zorn",
	"zorn_global":"zorn",
	"zorn_eea_global":"zorn",
	"zorn_ru_global":"zorn",
	"zorn_id_global":"zorn",
	"zorn_tr_global":"zorn",
	'wt86047_pro': 'wt86047_pro',
	"athens" : "athens",
	"athens_demo" : "athens",
	"songyuan" : "songyuan",
	"songyuan_demo" : "songyuan",
	"steppe_global" : "steppe",
	"leedsa_global" : "leedsa",
	"steppe_eea_global": "steppe",
	"mist_in_global": "mist",
	'wt86047': 'wt86047',
	'wt88047_pro': 'wt88047_pro',
	'ysl': 'ysl',
	'wt88047_pro_global': 'wt88047_pro',
	'wt88047': 'wt88047',
	'wt88047_global': 'wt88047',
	'wt93807': 'wt93807',
	'HM2013023_sg_global': 'wt98007',
	'ysl_global': 'ysl',
	'ysl_ru_global': 'ysl',
	'ysl_cl_Movistar_global': 'ysl',
	'alioth_ru_global': 'alioth',
	'alioth_in_global': 'alioth',
	'alioth_id_global': 'alioth',
	'alioth_tr_global': 'alioth',
	'haydn': 'haydn',
	'haydn_global': 'haydn',
	"chenfeng_demo": "chenfeng",
	"CHENFENGDEMO": "chenfeng",
	'haydn_eea_global': 'haydn',
	'haydn_eea_hg_global': 'haydn',
	'haydn_eea_or_global': 'haydn',
	'haydn_eea_tf_global': 'haydn',
	'haydn_eea_by_global': 'haydn',
	'haydn_eea_vf_global': 'haydn',
	'haydn_eea_sf_global': 'haydn',
	'haydn_eea_ti_global': 'haydn',
	'haydn_in_global': 'haydn',
	'ares': 'ares',
	'ares_in_global': 'ares',
	'munch': 'munch',
	'munch_tw_global': 'munch',
	'munch_global': 'munch',
	'munch_eea_global': 'munch',
	'munch_ru_global': 'munch',
	'munch_in_global': 'munch',
	'munch_id_global': 'munch',
	'munch_tr_global': 'munch',
	'ingres': 'ingres',
	'ingres_tw_global': 'ingres',
	"taiko_ep_stdee": "taiko",
	"zorn_ep_stdee": "zorn",
	"xuanyuan_ep_stdee": "xuanyuan",
	"rodin_ep_stdee": "rodin",
	"uke_ep_stdee": "uke",
	"muyu_ep_stdee": "muyu",
	"amethyst_ep_stdee" : "amethyst",
	"annibale_ep_stdee" : "annibale",
	"flourite_ep_stdee" : "flourite",
	"haotian_ep_stdee" : "haotian",
	"iolite_global": "iolite",
	"brussels_tw_global": "brussels",
	"brussels_global": "brussels",
	"brussels_dc_global": "brussels",
	"brussels_jp_global": "brussels",
	"iolite_tw_global": "iolite",
	"iolite_dc_global": "iolite",
	"iolite_eea_global": "iolite",
	"zephyr_tw_global": "zephyr",
	"zephyr_eea_global": "zephyr",
	"zephyr_global": "zephyr",
	"mist_global": "mist",
	"steppe_tw_global": "steppe",
	"leedsa_jp_global": "leedsa",
	"leedsa_id_global": "leedsa",
	"songyuan_global": "songyuan",
	"songyuan_eea_global": "songyuan",
	"songyuan_ru_global": "songyuan",
	"songyuan_tr_global": "songyuan",
	"songyuan_jp_global": "songyuan",
	"athens_tw_global": "athens",
	"athens_tr_global": "athens",
	"athens_global": "athens",
	"athens_id_global": "athens",
	"athens_ru_global": "athens",
	"athens_eea_global": "athens",
	"mist_tw_global": "mist",
	"songyuan_tw_global": "songyuan",
	"steppe_in_global": "steppe",
	"steppe_id_global": "steppe",
	"steppe_tr_global": "steppe",
	"lhasa": "lhasa",
	"lhasa_demo": "lhasa",
	"yingtian": "yingtian",
	"yingtian_demo": "yingtian",
	"steppe_dc_global": "steppe",
	"mist_eea_global" : "mist",
	"brussels_eea_global" : "brussels",
	"somalia_ep_stdee" : "somalia",
	"tornado_ep_stdee" : "tornado",
	"spring_ep_stdee" : "spring",
	"leedsa_eea_global" : "leedsa",
	"leedsa_ru_global" : "leedsa",
	"gold_th_as_global" : "gold",
	"GOLDTHASGlobal" : "gold",
	'ingres_global': 'ingres',
	'ingres_eea_global': 'ingres',
	'ingres_ru_global': 'ingres',
	'ingres_id_global': 'ingres',
	'ingres_tr_global': 'ingres',
	'rubens': 'rubens',
	'rubens_demo': 'rubens',
	'rubens_ep_stdee': 'rubens',
	'rubens_ep_yx': 'rubens',
	'matisse': 'matisse',
	'matisse_demo': 'matisse',
	'matisse_ep_stdee': 'matisse',
	'diting': 'diting',
	'diting_demo': 'diting',
	'diting_ep_stdee': 'diting',
	'diting_tw_global': 'diting',
	'diting_global': 'diting',
	'diting_eea_global': 'diting',
	'diting_ru_global': 'diting',
	'diting_tr_global': 'diting',
	'diting_cl_en_global': 'diting',
	"creek_global": "creek",
	'diting_lm_cr_global': 'diting',
	'diting_mx_at_global': 'diting',
	'diting_jp_global': 'diting',
	'THYMEDEMO': 'thyme',
	'mondrian': 'mondrian',
	"creek_tw_global": "creek",
	"flourite_demo" : "flourite",
	"flourite" : "flourite",
	"kunzite" : "kunzite",
	"creek_eea_global": "creek",
	"spring_in_global": "spring",
	"leedsa_tr_global": "leedsa",
	"iolite_in_global": "iolite",
	"creek_ru_global": "creek",
	"creek_id_global": "creek",
	"dew_tw_global": "dew",
	"dew_global": "dew",
	"dew_dc_global": "dew",
	"dew_eea_global": "dew",
	"dew_ru_global": "dew",
	"dew_id_global": "dew",
	"dew_tr_global": "dew",
	"spring": "spring",
	"KONGHOU": "konghou",
	"konghou": "konghou",
	"tornado_global": "tornado",
	"tornado_dc_global": "tornado",
	"malachite_gt_tg_global": "malachite",
	"piano": "piano",
	"piano_demo": "piano",
	"yupei": "yupei",
	"yupei_demo": "yupei",
	"pudding": "pudding",
	"pudding_demo": "pudding",
	"popsicle": "popsicle",
	"popsicle_demo": "popsicle",
	"pandora": "pandora",
	"pandora_demo": "pandora",
	"tornado": "tornado",
	"tornado_demo": "tornado",
	"creek_lm_cr_global": "creek",
	"klimt_jp_global": "klimt",
	"goya_global": "goya",
	"goya_id_global": "goya",
	"goya_eea_global": "goya",
	"goya_ru_global": "goya",
	"goya_tr_global": "goya",
	"klimt_global": "klimt",
	"klimt_eea_global": "klimt",
	"klimt_id_global": "klimt",
	"klimt_ru_global": "klimt",
	"klimt_tw_global": "klimt",
	"klimt_tr_global": "klimt",
	"flute_eea_global": "flute",
	"goya_tw_global": "goya",
	"goya_dc_global": "goya",
	"klimt_dc_global": "klimt",
	"goya_lm_cr_global": "goya",
	"flute_tw_global": "flute",
	"flute_ru_global": "flute",
	"flute_tr_global": "flute",
	"flute_global": "flute",
	"goya_mx_at_global": "goya",
	"klimt_mx_at_global": "klimt",
	"klimt_lm_cr_global": "klimt",
	"turner_tw_global": "turner",
	"turner_global": "turner",
	"dew_lm_cr_global": "dew",
	"tornado_tr_global": "tornado",
	"tornado_lm_cr_global": "tornado",
	"organ_eea_global": "organ",
	"spring_gt_tg_global": "spring",
	"creek_dc_global": "creek",
  "creek_tr_global": "creek",
	"flute_id_global": "flute",
	"organ_global": "organ",
	"organ_tw_global": "organ",
	"creek_mx_at_global": "creek",
	"SERENITYCLENGlobal": "serenity",
	"myron": "myron",
	"myron_demo": "myron",
	"annibale": "annibale",
	"annibale_demo": "annibale",
	"dew_gt_tg_global" : "dew",
	"spring_lm_cr_global": "spring",
	"tornado_eea_global": "tornado",
	"kunzite_demo" : "kunzite",
	"lapis" : "lapis",
	"lapis_demo" : "lapis",
	'mondrian_demo': 'mondrian',
	'mondrian_ep_stdee': 'mondrian',
	'mondrian_tw_global': 'mondrian',
	'mondrian_global': 'mondrian',
	'mondrian_eea_global': 'mondrian',
	'mondrian_ru_global': 'mondrian',
	'mondrian_tr_global': 'mondrian',
	'socrates': 'socrates',
	'socrates_demo': 'socrates',
	'socrates_ep_stdee': 'socrates',
	'rembrandt': 'rembrandt',
	'rembrandt_demo': 'rembrandt',
	'rembrandt_ep_stdee': 'rembrandt',
	'yunluo': 'yunluo',
	'yunluo_ep_stdee': 'yunluo',
	'yunluo_demo': 'yunluo',
	'yunluo_tw_global': 'yunluo',
	'yunluo_global': 'yunluo',
	'yunluo_eea_global': 'yunluo',
	'yunluo_ru_global': 'yunluo',
	'yunluo_in_global': 'yunluo',
	'yunluo_id_global': 'yunluo',
	'yunluo_tr_global': 'yunluo',
	'ice_tw_global': 'ice',
	'ice_global': 'ice',
	'ice_eea_global': 'ice',
	'ice_ru_global': 'ice',
	'ice_in_global': 'ice',
	'ice_id_global': 'ice',
	'ice_mx_tc_global': 'ice',
	'ice_lm_cr_global': 'ice',
	'ice_za_mt_global': 'ice',
	'ice_za_vc_global': 'ice',
	'angelicain_in_rf_global': 'angelicain',
	'frost_tw_global': 'frost',
	'frost_global': 'frost',
	'frost_eea_global': 'frost',
	'frost_ru_global': 'frost',
	'frost_id_global': 'frost',
	'frost_tr_global': 'frost',
	'citrus_tw_global': 'citrus',
	'citrus_global': 'citrus',
	'citrus_eea_global': 'citrus',
	'citrus_ru_global': 'citrus',
	'citrus_in_global': 'citrus',
	'citrus_id_global': 'citrus',
	'citrus_tr_global': 'citrus',
	'evergreen_tw_global': 'evergreen',
	'evergreen_global': 'evergreen',
	'evergreen_eea_global': 'evergreen',
	'evergreen_ru_global': 'evergreen',
	'evergreen_tr_global': 'evergreen',
	'rosemary_p_tw_global': 'rosemary_p',
	'rosemary_p_global': 'rosemary_p',
	'rosemary_p_eea_global': 'rosemary_p',
	'rosemary_p_ru_global': 'rosemary_p',
	'rosemary_p_id_global': 'rosemary_p',
	'rosemary_p_tr_global': 'rosemary_p',
	"lake_ru_global" : "lake",
	"LAKERUGlobal" : "lake",
	'surya_global': 'surya',
	"rodin_tw_global":"rodin",
	"rodin_ru_global":"rodin",
	"RODINTWGlobal":"rodin",
	"RODINRUGlobal":"rodin",
	'surya_eea_global': 'surya',
	'surya_ru_global': 'surya',
	'surya_in_global': 'surya',
	'surya_id_global': 'surya',
	'surya_tr_global': 'surya',
	'vayu_tw_global': 'vayu',
	'vayu_global': 'vayu',
	'vayu_eea_global': 'vayu',
	'vayu_ru_global': 'vayu',
	'vayu_in_global': 'vayu',
	'vayu_id_global': 'vayu',
	'xun_ru_global': 'xun',
	'xun_tr_global': 'xun',
	"ruyi_ru_global": "ruyi",
	"RUYIRUGlobal": "ruyi",
	"FLARETRGlobal": "flare",
	"flare_tr_global": "flare",
	"dada": "dada",
	"haotian": "haotian",
	"beryl_ep_stdee": "beryl",
	"BERYLEPSTDEE": "beryl",
	"rothko_jp_global": "rothko",
	"ROTHKOJPGlobal": "rothko",
	"uke": "uke",
	"muyu": "muyu",
	"amethyst_mx_at_global":"amethyst",
	"AMETHYSTMXATGlobal":"amethyst",
	"TANZANITEMXATGlobal":"tanzanite",
	"tanzanite_mx_at_global": "tanzanite",
	"OBSIDIANMXATGlobal":"obsidian",
	"obsidian_mx_at_global": "obsidian",
	"MALACHITEIDGlobal":"malachite",
	"malachite_id_global":"malachite",
	"rothko_ep_stdee": "rothko",
	"ROTHKOEPSTDEE": "rothko",
	"sapphiren_id_global": "sapphiren",
	"SAPPHIRENIDGlobal": "sapphiren",
	'vayu_tr_global': 'vayu',
	'moonstone_tw_global': 'moonstone',
	'moonstone_global': 'moonstone',
	'moonstone_eea_global': 'moonstone',
	'moonstone_ru_global': 'moonstone',
	'moonstone_in_global': 'moonstone',
	'moonstone_id_global': 'moonstone',
	'moonstone_tr_global': 'moonstone',
	"EMERALDRRUGlobal":"emerald_r",
	"SERENITYEEAGlobal":"serenity",
	"blue_dc_global": "blue",
	"BLUEDCGlobal": "blue",
	"SERENITYEEAORGlobal": "serenity",
	"SERENITYEEAVFGlobal": "serenity",
	"SERENITYEEABYGlobal": "serenity",
	"serenity_eea_or_global": "serenity",
	"serenity_eea_vf_global": "serenity",
	"serenity_eea_by_global": "serenity",
	"dijun":"dijun",
	"dijun_demo":"dijun",
	"jinghu":"jinghu",
	"jinghu_demo":"jinghu",
	"luming":"luming",
	"luming_demo":"luming",
	"serenity_eea_global":"serenity",
	"emerald_r_ru_global":"emerald_r"
}


def localData(codename):
	if platform == 'win32':
		devdata = json.loads(open('public/MRdata/data/devices/' + codename+'.json', 'r', encoding='utf-8').read()).__str__()
	elif platform == 'darwin':
		devdata = json.loads(open('public/MRdata/data/devices/' + codename+'.json', 'r', encoding='utf-8').read()).__str__()
	else:
		devdata = json.loads(open('/sdcard/Codes/NuxtMR/public/MRdata/data/devices/' + codename+'.json', 'r', encoding='utf-8').read()).__str__()
	return devdata


def loadJson(codename):
	if platform == 'win32':
		devdata = json.loads(open('public/MRdata/data/devices/' + codename+'.json', 'r', encoding='utf-8').read())
	elif platform == 'darwin':
		devdata = json.loads(open('public/MRdata/data/devices/' + codename+'.json', 'r', encoding='utf-8').read())
	else:
		devdata = json.loads(open('/sdcard/Codes/NuxtMR/public/MRdata/data/devices/' + codename+'.json', 'r', encoding='utf-8').read())
	return devdata


def writeData(filename):
	print('发现未收录版本')
	if platform == 'win32':
		file = open('public/MRdata/scripts/NewROMs.txt', 'a', encoding='utf-8')
	elif platform == 'darwin':
		file = open('public/MRdata/scripts/NewROMs.txt', 'a', encoding='utf-8')
	else:
		file = open('/sdcard/Codes/NuxtMR/public/MRdata/script/NewROMs.txt', 'a', encoding='utf-8')
	file.write(filename+'\n')
	file.close()


def writeFlag(flag, device):
	if platform == 'win32':
		file = open('public/MRdata/scripts/Flags.json', 'a', encoding='utf-8')
	elif platform == 'darwin':
		file = open('public/MRdata/scripts/Flags.json', 'a', encoding='utf-8')
	else:
		file = open('/sdcard/Codes/NuxtMR/public/MRdata/scripts/Flags.json', 'a', encoding='utf-8')
	file.write(f"\'{flag}\':\'{device}\',\n")
	file.close()


def getDeviceCode(filename):
	if "_" in filename:
		if "zip" in filename:
			if "miui" in filename:
				rec_seperator = "_"
				rec_spot = 1
			else:
				rec_seperator = "-ota_full"
				rec_spot = 0
			flag = filename.split(rec_seperator)[rec_spot]
			if flag in flags:
				codename = flags[flag]
				return codename
			else:
				print(flag)
				writeFlag(flag, "")
				return 0
		elif '.tgz' in filename:
			if "-A1" in filename:
				flag = filename.split('-images')[0]
			else:
				flag = filename.split('_images')[0]
		else:
			return 0
		if flag in flags:
			codename = flags[flag]
			if filename.split('_images')[0]:
				flag = filename.split('_images')[0]
				codename = flags[flag]
				if flag in flags:
					codename = flags[flag]
					return codename
				else:
					writeFlag(flag, "")
					return 0
		elif '.exe' in filename:
			if filename.split('_')[1]:
				flag = filename.split('_')[1]
				codename = flags[flag]
				if flag in flags:
					codename = flags[flag]
					return codename
				else:
					writeFlag(flag, "")
					return 0
		else:
			return 0
	else:
		return 0


def getFastboot(url):
	s = requests.Session()
	s.mount('http://', HTTPAdapter(max_retries=3))
	s.mount('https://', HTTPAdapter(max_retries=3))
	headers = {'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0',
				 'Connection': 'close'}
	try:
		response = s.post(url, headers=headers, json=True, timeout=(5, 10))
		if (response.status_code == 200):
			content = response.content.decode('utf8')
			if content == '':
				i = 0
			else:
				data = json.loads(content)['LatestFullRom']
				if len(data) > 0:
					checkExist(data['filename'])
				else:
					i = 0
		else:
			i = 0
	except requests.exceptions.RequestException as e:
		i = 0
	s.close()

def db_job(sql: str) -> Tuple[Tuple[Any, ...], ...]:
	cnx = None
	try:
		cnx = Connection(
			user=config.user,
			password=config.password,
			host=config.host,
			port=config.port,
			database=config.database,
			autocommit=True
		)
		cursor = cnx.cursor()
		cursor.execute(sql)
		result = cursor.fetchall()
		return result if result is not None else ()
	except Exception as e:
		print(sql, e)
		return ()
	finally:
		if cnx:
			cnx.close()


def db_job_latest(sql):
	cnx = None
	try:
		cnx = Connection(
			user=config.user,
			password=config.password,
			host=config.host,
			port=config.port,
			database=config.database,
			autocommit=True
			)
		cursor = cnx.cursor()
		cursor.execute(sql)
		return cursor.fetchone()
	except Exception as e:
		print(sql,e)
	finally:
		if cnx:
			cnx.close()

def stringify(s):
		return f"'{s}'"
def get_time(url):
	try:
		response = requests.head(url, allow_redirects=True)
		if 'Last-Modified' in response.headers:
			last_modified_str = response.headers['Last-Modified']
			date = datetime.strptime(last_modified_str, "%a, %d %b %Y %H:%M:%S %Z") + timedelta(hours=8)
			return date.strftime("%Y-%m-%d")
		else:
			return ""
	except requests.RequestException as e:
		return f"访问URL失败: {e}"
def get_version(filename):
	if ".zip" in filename:
		if "miui" in filename:
			version = filename.split("_")[2]
		else:
			version = filename.split("ota_full-")[1].split("-")[0]
	else:
		version = filename.split("images_")[1].split("_")[0]
	return version
def get_android(filename):
	if ".zip" in filename:
		if "miui" in filename:
			android = filename.split("_")[4].split(".zip")[0]
		else:
			android = filename.split("ota_full-")[1].split("-")[2]
	else:
		android = filename.split("images_")[1].split("_")[2]
	return android
def form_url(filename,version):
	return 'https://bkt-sgp-miui-ota-update-alisgp.oss-ap-southeast-1.aliyuncs.com/'+version+"/"+filename
def get_flag(filename):
	flag = 0
	if "_" in filename:
		if "zip" in filename:
			if "miui" in filename:
				rec_seperator = "_"
				rec_spot = 1
			else:
				rec_seperator = "-ota_full"
				rec_spot = 0
			flag = filename.split(rec_seperator)[rec_spot]
		elif '.tgz' in filename:
			flag = filename.split('_images')[0]
	return flag

def checkExist(filename):
	if 'blockota' in filename or 'miui-ota' in filename:
		i = 0
	else:
		newROM = open("public/MRData/scripts/NewROMs.txt", 'r', encoding='utf-8').read()
		if '_OS' in filename or '-OS' in filename or "A1" in filename:
			checkOSExist(filename)
		elif getDeviceCode(filename) == 0:
			writeData(filename)
		elif filename in localData(getDeviceCode(filename)) or filename in newROM:
			i = 0
		else:
			data = getData(filename)
			if isinstance(data, int) and data == 0:
				return 0
			else:
				device, code, android, version, type, bigver, region,tag,zone, branch, filetype, filename = data
				checkDatabase(device, code, android, version, type, bigver, region,tag,zone, branch, filetype, filename)
				add_rom_to_json(device, code, android, version, filetype, filename, devdata=None, tag=tag)
				writeData(filename)

def getBranchcode(filename):
	if filename.endswith(".zip"):
		if filename.startswith("miui"):
			branchCode = filename.split("_")[1]
			get_sql = "SELECT code FROM devices WHERE branchcode = %s" % (stringify(branchCode))
			if len(db_job(get_sql)) > 0:
				return db_job(get_sql)[0][0]
			else:
				return 0
		else:
			return filename.split("-")[0]
	elif filename.endswith(".tgz"):
		return filename.split('_images')[0]

def getRegion(filename):
	if ".zip" in filename:
		if filename.startswith("miui"):
			branchCode = filename.split("_")[1]
			get_sql = "SELECT region FROM devices WHERE branchcode = %s" % (stringify(branchCode))
			if len(db_job(get_sql)) > 0:
				if db_job(get_sql)[0][0] is None:
					return ""
				else:
					return db_job(get_sql)[0][0]
			else:
				return ""
		else:
			device_code = getDeviceCode(filename)
			if filename.split("_")[0] == str(device_code) + "-ota":
				return "cn"
			else:
				return filename.split("_")[1].split('-')[0]
	else:
		code = filename.split('_images')[0]
		get_sql = f"SELECT region FROM devices WHERE code = %s" % (stringify(code))
		if len(db_job(get_sql)) > 0:
			if db_job(get_sql)[0][0] is None:
				return ""
			else:
				return db_job(get_sql)[0][0]
		else:
			 return ""
	
def getTag(filename):
	if ".zip" in filename:
		if filename.startswith("miui"):
			branchCode = filename.split("_")[1]
			get_sql = "SELECT tag FROM devices WHERE branchcode = %s" % (stringify(branchCode))
			if len(db_job(get_sql)) > 0:
				if db_job(get_sql)[0][0] is None:
					return ""
				else:
					return db_job(get_sql)[0][0]
			else:
				return ""
		else:
			code = filename.split("-")[0]
			if "CNXM" in filename:
				if get_version(filename).split(".")[3] == 0 or get_version(filename).split(".")[3] == "0":
					return "CnOO"
				else:
					return "CnOB"
			else:
				get_sql = f"SELECT tag FROM devices WHERE code = %s" % (stringify(code))
				if len(db_job(get_sql)) > 0:
					if db_job(get_sql)[0][0] is None:
						return ""
					else:
						return db_job(get_sql)[0][0]
				else:
					return ""
	else:
		code = filename.split("-")[0]
		get_sql = f"SELECT tag FROM devices WHERE code = %s" % (stringify(code))
		if len(db_job(get_sql)) > 0:
			if db_job(get_sql)[0][0] is None:
				return ""
			else:
				return db_job(get_sql)[0][0]
		else:
			return ""
def getCode(filename):
	if ".zip" in filename:
		if "-ota_full" in filename:
			return filename.split("-")[0]
		else:
			code = filename.split("_")[1]
		get_sql = f"SELECT code FROM devices WHERE branchcode = '{code}'"
		if len(db_job(get_sql)) > 0:
			return db_job(get_sql)[0][0]
		else:
			return 0
	elif ".tgz" in filename:
		return filename.split('_images')[0]

# 日期型 MIUI 内测版本号（如 8.4.8、22.11.23）的大版本分界，取自库中已有数据的大版本切换点
LEGACY_MIUI_BIGVER_CUTOFFS = [
	((23, 5, 6), "MIUI 14"),
	((22, 1, 4), "MIUI 13"),
	((21, 1, 4), "MIUI 12.5"),
	((20, 5, 3), "MIUI 12"),
	((9, 9, 26), "MIUI 11"),
	((8, 6, 14), "MIUI 10"),
	((7, 8, 10), "MIUI 9"),
	((6, 6, 7), "MIUI 8"),
	((5, 8, 13), "MIUI 7"),
	((4, 8, 15), "MIUI 6"),
	((3, 3, 1), "MIUI V5"),
	((1, 12, 23), "MIUI V4"),
]

def getLegacyMiuiBigver(version):
	"""日期型版本号（8.4.8、22.11.23）推导 MIUI 大版本，非该格式返回空串"""
	if not re.match(r"^\d{1,2}\.\d{1,2}\.\d{1,2}$", version):
		return ""
	current = tuple(int(item) for item in version.split("."))
	for cutoff, bigver in LEGACY_MIUI_BIGVER_CUTOFFS:
		if current >= cutoff:
			return bigver
	return "MIUI V3"

def getData(filename):
	if "miui" in filename:
		filetype = "recovery"
		android = filename.split("_")[4].split(".zip")[0]
		version = filename.split("_")[2]
		branchcode = filename.split("_")[1]
		get_sql = "SELECT code,device FROM devices WHERE branchcode = %s" % (stringify(branchcode))
		data = db_job_latest(get_sql)
		if data is None:
			# 旧版内测包文件名里是 CETUSPRE 这类大写无下划线代号，库中存的是 cetus_pre
			get_sql = "SELECT code,device FROM devices WHERE REPLACE(LOWER(branchcode),'_','') = %s" % (stringify(branchcode.replace("_", "").lower()))
			data = db_job_latest(get_sql)
		if data is not None:
			code = data[0]
			device = data[1]
		else:
			print(branchcode)
			if ".EP" in filename:
				devtag = branchcode.split("EPS")[0].lower()
			else:
				# 只有 V12.5.3.0.XXX 这类带设备段的版本号才能推导 devtag，日期版本（8.4.8/22.11.23）无法推导
				version_parts = version.split(".")
				if len(version_parts) < 5:
					print(f"无法从版本号 {version} 推导 devtag，跳过 {filename}")
					return 0
				devtag = version_parts[4][1:3]
			ver_code = version[-4:]
			info = db_job_latest("SELECT tag,code,region FROM branches WHERE vercode = %s" % (stringify(ver_code)))
			info = db_job_latest("SELECT tag,code,region FROM branches WHERE vercode = %s" % (stringify(ver_code)))
			if info and isinstance(info, tuple):
				tag,code,region = [item for item in info]
				device_data = db_job_latest("SELECT device FROM devices WHERE devtag = %s" % (stringify(devtag)))
				if device_data and isinstance(device_data, tuple):
					device = device_data[0]
					code = device+code
					ins_sql = "INSERT INTO devices(device,devtag,code,tag,region,devcode,branchcode) VALUES (%s,%s,%s,%s,%s,%s,%s)" % (stringify(device),stringify(devtag),stringify(code),stringify(tag),stringify(region),stringify(version[-6:]),stringify(filename.split("_")[1]))
					db_job_latest(ins_sql)
				else:
					device = None
			else:
				tag,code,region = None, None, None
				device = None
	else:
		if filename.endswith(".tgz"):
			filetype = "fastboot"
			if "-images" in filename:
				android = filename.split("images-")[1].split("-")[3]
				version = filename.split("images-")[1].split("-")[0]
				code = filename.split('-images')[0]
			else:
				android = filename.split("images_")[1].split("_")[2]
				version = filename.split("images_")[1].split("_")[0]
				code = filename.split('_images')[0]
		else:
			filetype = "recovery"
			android = filename.split("ota_full-")[1].split("-")[2]
			version = filename.split("ota_full-")[1].split("-")[0]
			code = filename.split("-ota_full")[0]
		data = db_job_latest("SELECT device FROM roms where code = %s" % (stringify(code)))
		if data is not None:
			device = data[0]
		else:
			device_data = db_job_latest("SELECT device FROM devices where code = %s" % (stringify(code)))
			if device_data is not None:
				device = device_data[0]
			else:
				device = None  # 或者设置一个默认值
	if version.startswith('V'):
		type = "MIUI"
		bigver = "MIUI " + version.split('V')[1].split('.')[0]
	elif version.startswith('OS'):
		type = "HyperOS"
		bigver = "HyperOS " + version.split('OS')[1].split('.')[0]
	elif version.startswith('A'):
		type = "STAN"
		bigver = "STAN " + version.split('.')[0]
	else:
		legacy_bigver = getLegacyMiuiBigver(version)
		if legacy_bigver:
			type = "MIUI"
			bigver = legacy_bigver
		else:
			type = ""
			bigver = ""
	if code == 0:
		return 0
	else:
		if "CNXM" in version:
			if version.split(".")[3] == 0 or version.split(".")[3] == "0":
				tag = "CnOO"
			else:
				tag = "CnOB"
			region = "cn"
			zone = 1
		else:
			info_sql = "SELECT region,tag,zone FROM roms WHERE code = %s" % (stringify(code))
			data = db_job_latest(info_sql)
			if data is not None:
				if len(data) > 0:
					region,tag,zone = [item for item in data]
				else:
					# 当data为空元组时，重新查询
					data = db_job_latest(info_sql)
					if data is not None and len(data) > 0:
						region, tag, zone = data
					else:
						# 如果仍然没有数据，设置默认值
						region, tag, zone = "", "", 2
			else:
				data = db_job_latest("SELECT region,tag FROM devices WHERE code = %s" % (stringify(code)))
				if data is not None and len(data) > 0:
					region,tag = data
					if region == "cn":
						zone = 1
					else:
						zone = 2
				else:
					# 如果devices表也没有数据，设置默认值
					region, tag, zone = "", "", 2
	return device, code, android, version, type, bigver, region,tag,zone, "F", filetype, filename
	
def checkDatabase(device, code, android, version, type, bigver, region,tag,zone,branch, filetype, filename):
	if filetype == "recovery":
		checkpoint = "recovery"
	else:
		if "chinatelecom" in filename:
			checkpoint = "ctelecom"
		elif "chinaunicom" in filename:
			checkpoint = "cunicom"
		elif "chinamobile" in filename:
			checkpoint = "cmobile"
		else:
			checkpoint = "fastboot"
	get_sql = f"SELECT id,{checkpoint},others FROM roms WHERE code = %s and version = %s" % (stringify(code), stringify(version))
	data = db_job_latest(get_sql)
	if data is not None:
		if len(data) > 0:
			if data[1] == filename:
				pass
			elif data[1] == None:
				if filetype == "recovery":
					beta_date = stringify(get_time(form_url(filename,version)))
					upd_sql = f"UPDATE roms SET {checkpoint} = %s, beta_date = %s WHERE id = %d" % (stringify(filename),beta_date, data[0])
				else:
					public_date = stringify(get_time(form_url(filename,version)))
					upd_sql = f"UPDATE roms SET {checkpoint} = %s, public_date = %s WHERE id = %d" % (stringify(filename),public_date, data[0])
				db_job_latest(upd_sql)
			else:
				if data[2] == None or data[2] == "":
					others = []
					others.append(filename)
					update_sql = f"UPDATE roms SET others = '{json.dumps(others)}' WHERE id = %d" % (data[0])
					db_job_latest(update_sql)
				elif filename in data[2]:
					pass
				else:
					others = list(json.loads(data[2]))
					others.append(filename)
					update_sql = f"UPDATE roms SET others = '{json.dumps(others)}' WHERE id = %d" % (data[0])
					db_job_latest(update_sql)
			# 写入后主动检查完整度并补录（只补空字段，失败不影响主流程）
			supplement_rom_info(data[0])
		else:
			print(filename)
	else:
		insdate = stringify(date.today().strftime("%Y-%m-%d"))
		release_date = stringify(date.today().strftime("%Y-%m-%d"))
		if filetype == "fastboot":
			public_date = stringify(get_time(form_url(filename,version)))
			ins_sql = f"INSERT INTO roms (zone,device,code,android,version,type,bigver,region,tag,branch,{checkpoint},release_date,insdate, public_date) VALUES (%d,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)" % (zone, stringify(device), stringify(code), stringify(android), stringify(version), stringify(type), stringify(bigver), stringify(region), stringify(tag), stringify(branch), stringify(filename), release_date, insdate, public_date)
		else:
			beta_date = stringify(get_time(form_url(filename,version)))
			public_date = stringify(None)
			ins_sql = f"INSERT INTO roms (zone,device,code,android,version,type,bigver,region,tag,branch,{checkpoint},release_date,beta_date,insdate) VALUES (%d,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)" % (zone, stringify(device), stringify(code), stringify(android), stringify(version), stringify(type), stringify(bigver), stringify(region), stringify(tag), stringify(branch), stringify(filename), release_date, beta_date, insdate)
		db_job_latest(ins_sql)
		new_row = db_job_latest(
			f"SELECT id FROM roms WHERE code = %s AND version = %s ORDER BY id DESC LIMIT 1"
			% (stringify(code), stringify(version)))
		if new_row:
			supplement_rom_info(new_row[0])


# ==================== 写入后完整性检查与补录 ====================

# Fastboot 全量包查询接口（与 getCurrentFastboot.py 一致）
FASTBOOT_API = "https://update.intl.miui.com/updates/miota-fullrom.php?d="


def _blank(value):
	"""空值判断：None / 空串 / 空 JSON 数组 / 字面量 null"""
	if value is None:
		return True
	text = str(value).strip()
	return text in ("", "[]") or text.lower() == "null"


def _head_date(url, timeout=10):
	"""HEAD 请求取文件最后修改日期（+8 小时），失败返回空串

	不能用 get_time()：它在失败时会回落成空串或错误文本，补录时不应写库。
	"""
	try:
		response = requests.head(url, allow_redirects=True, timeout=timeout)
		last_modified = response.headers.get('Last-Modified')
		if not last_modified:
			return ""
		return (datetime.strptime(last_modified, "%a, %d %b %Y %H:%M:%S %Z")
				+ timedelta(hours=8)).strftime("%Y-%m-%d")
	except (requests.RequestException, ValueError):
		return ""


def _supplement_changelog_form(device, code, region, branch, zone, android, version):
	"""构造补录用的 OTA 表单（字段与 fetch_changelog.build_changelog_form 一致）"""
	form = dict(MiOTAForm)
	form['options'] = dict(form.get('options') or {})
	form['d'] = code
	form['r'] = 'CN' if region == 'cn' else ('GL' if region == 'global' else region)
	form['b'] = branch
	form['pn'] = code.split('_global')[0] if '_global' in code else code
	form['c'] = android or '14'
	form['sdk'] = sdk.get(android, sdk.get((android or '').split('.0')[0], '36'))
	form['p'] = device or code
	form['options']['zone'] = zone
	os_ver = version.replace('OS1', 'V816') if 'OS1' in version else version
	form['v'] = os_ver
	form['ov'] = os_ver
	form['options']['cv'] = os_ver
	form['l'] = 'zh_CN' if region == 'cn' else 'en_US'
	return form


def _supplement_strip_log(data):
	"""把 {模块: {'txt': [...]}} 压成 {模块: [...]}"""
	result = {}
	for key, value in (data or {}).items():
		if isinstance(value, dict) and 'txt' in value:
			result[key] = value['txt']
		else:
			result[key] = value
	return result


def _supplement_clean_log(d):
	"""清理日志中的特殊字符（与 fetch_changelog.clean_log 保持一致）"""
	if isinstance(d, dict):
		return {k: _supplement_clean_log(v) for k, v in d.items()
				if v and not (isinstance(v, str) and v.isspace())}
	if isinstance(d, list):
		return [_supplement_clean_log(v) for v in d
				if v and not (isinstance(v, str) and v.isspace())]
	if isinstance(d, str):
		return d.replace('\b', '').replace('\t', '').replace('%', '$$') \
			.replace('"', '^').replace("'", "^").replace('\n', '')
	return d


def _supplement_fetch_changelog(form, version):
	"""请求更新日志接口，返回 {'changelog': 原文 JSON 字符串或 None, 'recovery': 包名}

	不带任何写库副作用（区别于 getFromApi / checkExist），可安全用于补录。
	"""
	headers = {'user-agent': 'Dalvik/2.1.0 (Linux; U; Android 13; MI 9 Build/TKQ1.220829.002)',
			   'Connection': 'Keep-Alive',
			   'Content-Type': 'application/x-www-form-urlencoded',
			   'Cache-Control': 'no-cache',
			   'Host': 'update.miui.com',
			   'Accept-Encoding': 'gzip',
			   'Cookie': 'serviceToken=;'}
	data = 'q=' + miui_encrypt(json.dumps(form)) + '&s=1&t='
	try:
		response = requests.post(check_url, headers=headers, data=data, timeout=(5, 10))
		if response.status_code != 200:
			return None
		result = miui_decrypt(response.text.split('q=')[0])
	except Exception:
		return None
	if not isinstance(result, dict):
		return None

	log = None
	recovery = ""
	for key in ('CurrentRom', 'LatestRom'):
		rom = result.get(key)
		if isinstance(rom, dict) and rom.get('version') == version:
			log = rom.get('changelog')
			recovery = (rom.get('filename') or '').split('?')[0]
			break
	if not recovery:
		latest = result.get('LatestRom')
		if isinstance(latest, dict):
			recovery = (latest.get('filename') or '').split('?')[0]
	cleaned = json.dumps(_supplement_strip_log(_supplement_clean_log(log)), ensure_ascii=False) if log else None
	return {'changelog': cleaned, 'recovery': recovery}


def _supplement_fastboot(code, branch, region, version):
	"""请求 Fastboot 全量包接口，返回与当前 version 匹配的包名（无匹配返回空串）"""
	url = (FASTBOOT_API + str(code or '') + "&b=" + str(branch or 'F')
		   + "&r=" + str(region or 'cn') + "&n=")
	headers = {'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
			   'Connection': 'close'}
	try:
		response = requests.post(url, headers=headers, timeout=(5, 10))
		if response.status_code != 200:
			return ""
		data = json.loads(response.content.decode('utf8') or '{}')
	except (requests.RequestException, ValueError):
		return ""
	roms = data.get('LatestFullRom')
	if isinstance(roms, dict):
		roms = [roms]
	if not isinstance(roms, list):
		return ""
	for rom in roms:
		filename = (rom or {}).get('filename') or ''
		if filename and version and version in filename:
			return filename
	return ""


def supplement_rom_info(rom_id):
	"""写入后完整性检查：补录 exporter 会导出的缺失信息

	只补空字段，不覆盖已有值；任一步失败都只打印，不影响主写入流程。
	补录项：logs / recovery / fastboot / aspatch / beta_date / public_date /
	release_date / insdate，有改动时同步 update_date。
	"""
	if not rom_id:
		return
	try:
		from database import DatabaseManager
	except Exception as exc:
		print(f"[补录] 数据库模块不可用：{type(exc).__name__}: {exc}")
		return
	try:
		row = DatabaseManager.query_one(
			"SELECT device, code, region, branch, android, version, zone, "
			"recovery, fastboot, beta_date, release_date, public_date, insdate, logs, aspatch "
			"FROM roms WHERE id = %s", params=(rom_id,))
	except Exception as exc:
		print(f"[补录] 读取 id={rom_id} 失败：{type(exc).__name__}: {exc}")
		return
	if not row:
		return

	(device, code, region, branch, android, version, zone, recovery, fastboot,
	 beta_date, release_date, public_date, insdate, logs, aspatch) = row
	updates = {}

	# 1. 更新日志 + 卡刷包：接口一次返回，能补则一起补
	need_recovery = _blank(recovery)
	need_logs = _blank(logs)
	if need_recovery or need_logs:
		changelog = ""
		try:
			form = _supplement_changelog_form(device, code, region, branch, zone, android, version)
			result = _supplement_fetch_changelog(form, version) or {}
			changelog = result.get('changelog') or ""
			latest_recovery = result.get('recovery') or ""
			if need_recovery and latest_recovery and version and version in latest_recovery:
				recovery = latest_recovery
				updates['recovery'] = recovery
		except Exception as exc:
			print(f"[补录] id={rom_id} 更新日志请求失败：{type(exc).__name__}: {exc}")
		if need_logs and changelog:
			try:
				from logs_store import LogStore
				column = LogStore.ZH_COLUMN if region == 'cn' else LogStore.EN_COLUMN
				updates['logs'] = LogStore.write_logs({column: json.loads(changelog)})
			except Exception as exc:
				print(f"[补录] id={rom_id} 日志入库失败：{type(exc).__name__}: {exc}")

	# 2. 线刷包
	if _blank(fastboot):
		filename = _supplement_fastboot(code, branch, region, version)
		if filename:
			fastboot = filename
			updates['fastboot'] = filename

	# 3. 安全补丁
	if _blank(aspatch) and not _blank(recovery):
		try:
			metadata = extract_ota_metadata(form_url(recovery, version), 'recovery', timeout=30)
			asp = metadata['post'].get('security_patch_level') if metadata and metadata.get('post') else None
			if asp:
				updates['aspatch'] = asp
		except Exception as exc:
			print(f"[补录] id={rom_id} 安全补丁获取失败：{type(exc).__name__}: {exc}")

	# 4. 各类日期（只补空值）
	if _blank(beta_date) and not _blank(recovery):
		value = _head_date(form_url(recovery, version))
		if value:
			updates['beta_date'] = value
	if _blank(public_date) and not _blank(fastboot):
		value = _head_date(form_url(fastboot, version))
		if value:
			updates['public_date'] = value
	today = date.today().strftime("%Y-%m-%d")
	if _blank(insdate):
		updates['insdate'] = today
	if _blank(release_date):
		updates['release_date'] = today

	if not updates:
		return
	updates['update_date'] = int(datetime.now().timestamp())
	assignments = ', '.join(f"{column} = %s" for column in updates)
	try:
		DatabaseManager.execute(
			f"UPDATE roms SET {assignments} WHERE id = %s",
			params=tuple(updates.values()) + (rom_id,), raise_on_error=True)
		print(f"[补录] id={rom_id} 已补充：{', '.join(updates)}")
	except Exception as exc:
		print(f"[补录] id={rom_id} 写库失败：{type(exc).__name__}: {exc}")



def checkOSExist(filename):
	if platform == "win32":
		OSPath = 'D:/Projects/HyperOS.fans/Web/public/data/devices/'
		OSnewROM = open("D:/Projects/HyperOS.fans/Web/public/data/scripts/NewROMs.txt", 'r', encoding='utf-8').read()
		newROM = open("public/MRData/scripts/NewROMs.txt", 'r', encoding='utf-8').read()
	elif platform == "darwin":
		OSPath = '../HyperOS.fans/public/data/devices/'
		OSnewROM = open("../HyperOS.fans/public/data/scripts/NewROMs.txt", 'r', encoding='utf-8').read()
		newROM = open("public/MRData/scripts/NewROMs.txt", 'r', encoding='utf-8').read()
	else:
		OSPath = '/sdcard/Codes/NuxtMR/public/MRdata/data/devices/'
		OSnewROM = open("/sdcard/Codes/NuxtMR/public/MRdata/scripts/NewROMs.txt", 'r', encoding='utf-8').read()
		newROM = open("/sdcard/Codes/NuxtMR/public/MRdata/scripts/NewROMs.txt", 'r', encoding='utf-8').read()
	if "zip" in filename:
		if "miui" in filename:
			rec_seperator = "_"
			rec_spot = 1
		else:
			rec_seperator = "-ota_full"
			rec_spot = 0
		flag = filename.split(rec_seperator)[rec_spot]
	elif "tgz" in filename:
		if "-images" in filename:
			flag = filename.split('-images')[0]
		else:
			flag = filename.split('_images')[0]
	else:
		flag = None
	
	if "PISSARROINFKGlobal" in filename:
		devdata = json.loads(open(OSPath+'pissarro_in.json', 'r', encoding='utf-8').read())
	elif flag is not None and flag in flags:
		devdata = json.loads(open(OSPath+flags[flag]+'.json', 'r', encoding='utf-8').read())
	else:
		print(f"Warning: Cannot determine device flag for filename: {filename}")
		return
	if filename in str(devdata) or filename in OSnewROM or filename in newROM:
		i = 0
	else:
		result = getData(filename)
		if isinstance(result, int):
			print(f"Warning: getData returned invalid result (0) for filename: {filename}")
			return
		device, code, android, version, type, bigver, region, tag, zone, branch, filetype, filename = result
		checkDatabase(device, code, android, version, type, bigver, region, tag, zone, branch, filetype, filename)
		writeData(filename)


miui_key = b'miuiotavalided11'
miui_iv = b'0102030405060708'
check_url = 'https://update.miui.com/updates/miotaV3.php'


def miui_decrypt(encrypted_response):
	decipher = AES.new(miui_key, AES.MODE_CBC, miui_iv)
	decrypted = decipher.decrypt(base64.b64decode(encrypted_response))
	plaintext = decrypted.decode('utf-8').strip()
	pos = plaintext.rfind('}')
	if pos != -1:
		return json.loads(plaintext[:pos + 1])
	else:
		return json.loads(plaintext)


def miui_encrypt(json_request):
	cipher = AES.new(miui_key, AES.MODE_CBC, miui_iv)
	cipher_text = cipher.encrypt(
		pad(bytes(str(json_request), encoding='ascii'), AES.block_size))
	encrypted_request = urllib.parse.quote(base64.b64encode(
		cipher_text).decode('utf-8')).replace('/', '%2F')
	return encrypted_request


def MiFirm(url):
	options = Options()
	driver = webdriver.Edge(options=options)
	driver.get(url)
	soup = BeautifulSoup(driver.page_source, 'lxml')
	td_tags = soup.find_all('td')
	filtered_td_tags = [
		td for td in td_tags if 'zip' in td.text or 'tgz' in td.text]
	for tag in filtered_td_tags:
		checkExist(tag.text)


def MiFirm2(url):
	response = requests.post(url)
	if (response.status_code == 200):
		content = response.content.decode("utf8")
		if content == "":
			i = 0
		else:
			soup = BeautifulSoup(content, 'lxml')
			table_tags = soup.find_all("table", class_="firm_data")
			for tag in table_tags:
				tdtags = BeautifulSoup(str(tag), 'lxml')
				tds = tdtags.find_all("td")
				for td in tds:
					if ".tgz" in td.text or ".zip" in td.text:
						checkExist(td.text)
					else:
						i = 0


MiOTAForm = {
	'a': '0',
	'b': 'X',
	'c': '14',
	'unlock': '0',
	'd': 'fuxi',
	'lockZoneChannel': '',
	'f': '1',
	'g': 'a3e178346e97182fa11631a197801c4d',
	'channel': '',
	'i': '4178f5336815cc2a4641611c1619834817ab14bd0b4c7396a55be2f172c95a56',
	'i2': 'b92243889a47bc62dc8b5fb4f50ce60c373553e4221d3ebc4b3bd9791ccaa0a7',
	'isR': '0',
	'l': 'zh_CN',
	'sys': '0',
	'n': '',
	'p': 'fuxi',
	'r': 'CN',
	'bv': '14',
	'v': 'MIUI-V14.0.23.9.12.DEV',
	'id': '',
	'sn': '0x77309938',
	'sdk': '29',
	'pn': 'fuxi',
	'options': {'zone': 1, 'hashId': '2371ef99a72a282c', 'ab': '0', 'previewPlan': '0', 'sv': 3, 'av': '8.3.1', 'cv': 'V14.0.23.9.12.DEV'}}

MiOTAForm2 = {
	'a': '0',
	'b': 'F',
	'c': '10',
	'unlock': '0',
	'd': 'cepheus_eea_or_global',
	'f': '1',
	'g': 'a3e178346e97182fa11631a197801c4d',
	'channel': '',
	'isR': '0',
	'l': 'zh_CN',
	'sys': '0',
	'n': '',
	'r': 'CN',
	'bv': '14',
	'v': 'MIUI-V12.0.6.0.QFAEUOR',
	'id': '',
	'sn': '0x77309938',
	'sdk': '33',
	'pn': 'cepheus_eea',
	'options': {'zone': 2, 'hashId': '2371ef99a72a282c', 'ab': '0', 'previewPlan': '0'}}


def OTAFormer(device, code, region, branch, zone, android, version):
	MiOTAForm2['d'] = code
	if region == 'cn':
		MiOTAForm2['pn'] = code
	else:
		if code == device + "_global":
			MiOTAForm2['pn'] = code
		else:
			MiOTAForm2['pn'] = code.split('_global')[0]
	MiOTAForm2['b'] = branch
	MiOTAForm2['options']['zone'] = zone
	if android == '':
		print(device, version, "请补充安卓版本")
		MiOTAForm2['c'] = '14'
	else:
		MiOTAForm2['c'] = android.split('.0')[0]
	MiOTAForm2['sdk'] = sdk[android.split('.0')[0]]
	MiOTAForm2['v'] = 'MIUI-' + version
	# print(version)
	return json.dumps(MiOTAForm2)


def versionAdd(version, add):
	parts = [version.split('.')[0],version.split('.')[1],str(int(version.split('.')[2])+add),"0",version.split('.')[4]]
	separator = "."
	return separator.join(parts)


def getFromApi(encrypted_data, device):
	headers = {'user-agent': 'Dalvik/2.1.0 (Linux; U; Android 13; MI 9 Build/TKQ1.220829.002)',
				 'Connection': 'Keep-Alive',
				 'Content-Type': 'application/x-www-form-urlencoded',
				 'Cache-Control': 'no-cache',
				 'Host': 'update.miui.com',
				 'Accept-Encoding': 'gzip',
				 'Content-Length': '795',
				 'Cookie': 'serviceToken=;'
				 }
	data = 'q=' + encrypted_data + '&s=1&t='
	devdata = json.loads(open('public/MRdata/data/devices/' +
						 device+'.json', 'r', encoding='utf-8').read())
	session = requests.Session()
	retries = Retry(total=5, backoff_factor=1, status_forcelist=[500, 502, 503, 504])
	session.mount('http://', HTTPAdapter(max_retries=retries))
	session.mount('https://', HTTPAdapter(max_retries=retries))
	try:
		response = session.post(check_url, headers=headers, data=data, timeout=(5, 10))
		print('\r', datetime.now().strftime("%Y-%m-%d %H:%M:%S"), '\t正在抓取' +
				devdata['zh-cn']+'(' + devdata['codename']+')					', end='')
		if response.status_code != 200:
			i = 0
		else:
			resdata = miui_decrypt(response.text.split('q=')[0])
			if 'LatestRom' in resdata:
				package = resdata['LatestRom']['filename'].split('?')[0]
				# print(package)
				checkExist(package)
				return 1
			if 'CurrentRom' in resdata:
				package = resdata['CurrentRom']['filename'].split('?')[0]
				# print(package)
				checkExist(package)
				return 1
			else:
				return 0
		response.close()
	except requests.exceptions.RequestException as e:
		print(f"请求失败: {e}")


def getFromApi2(encrypted_data, device):
	headers = {'user-agent': 'Dalvik/2.1.0 (Linux; U; Android 13; MI 9 Build/TKQ1.220829.002)',
				 'Connection': 'Keep-Alive',
				 'Content-Type': 'application/x-www-form-urlencoded',
				 'Cache-Control': 'no-cache',
				 'Host': 'update.miui.com',
				 'Accept-Encoding': 'gzip',
				 'Content-Length': '795',
				 'Cookie': 'serviceToken=;'
				 }
	data = 'q=' + encrypted_data + '&s=1&t='
	response = requests.post(check_url, headers=headers, data=data)
	if response.status_code != 200:
		print(json.loads(response.text))
	else:
		data = miui_decrypt(response.text.split('q=')[0])
		print(data)
		if 'LatestRom' in data:
			package = data['LatestRom']['filename'].split('?')[0]
			checkExist(package)
			return 1
		elif 'CurrentRom' in data:
			package = data['CurrentRom']['filename'].split('?')[0]
			checkExist(package)
			return 1
		else:
			return 0
	response.close()


def getChangelog(encrypted_data, device):
	headers = {'user-agent': 'Dalvik/2.1.0 (Linux; U; Android 13; MI 9 Build/TKQ1.220829.002)',
				 'Connection': 'Keep-Alive',
				 'Content-Type': 'application/x-www-form-urlencoded',
				 'Cache-Control': 'no-cache',
				 'Host': 'update.miui.com',
				 'Accept-Encoding': 'gzip',
				 'Content-Length': '795',
				 'Cookie': 'serviceToken=;'
				 }
	data = 'q=' + encrypted_data + '&s=1&t='
	devdata = json.loads(open('public/MRdata/data/devices/'+device+'.json', 'r', encoding='utf-8').read())
	response = requests.post(check_url, headers=headers, data=data)
	if response.status_code != 200:
		i = 0
	else:
		data = miui_decrypt(response.text.split('q=')[0])
		if 'LatestRom' in data:
			print("最新版本更新日志：")
			print_log(data["LatestRom"]["changelog"])
		if 'CurrentRom' in data:
			print("\n当前版本更新日志：")
			print_log(data["CurrentRom"]["changelog"])
		else:
			print(data)
			return 0
	response.close()


def print_log(log):
	for module in log:
		print(module)
		for entry in log[module]['txt']:
			print(entry)

def get_platform_path(relative_path):
	"""获取平台相关的文件路径"""
	return os.path.join(relative_path)

def parse_version(version):
	"""解析版本号为可比较的元组"""
	try:
		if version.startswith("OS"):
			body = version[2:]
		elif version.startswith("A"):
			body = version[1:]
		else:
			# 处理MIUI版本号，如V14.0.1.0
			body = version.lstrip('V')
		version_part = body.split(".")
		numeric_parts = tuple(map(int, version_part[:4]))
		return numeric_parts
	except Exception:
		return None

def compare(v1, v2):
	if v1 is None or v2 is None:
		return False
	parsed_v1 = parse_version(v1)
	parsed_v2 = parse_version(v2)
	if parsed_v1 is None or parsed_v2 is None:
		return False
	return parsed_v1 > parsed_v2

def add_rom_to_json(device, code, android, version, filetype, filename, devdata=None, tag=None):
	"""添加 ROM 到 JSON 文件"""
	if devdata is None:
		device_file = get_platform_path(f"public/MRData/data/devices/{device}.json")
		try:
			with open(device_file, 'r', encoding='utf-8') as f:
				devdata = json.load(f)
		except Exception as e:
			print(f"读取文件错误: {e}")
			return None
	# 根据版本号判断 ROM 所属分支类型（用于区分同 code 下的开发版/正式版分支）
	version_upper = version.upper()
	is_dev = "DEV" in version_upper
	is_cn_stable = "CNXM" in version_upper
	# 从文件名识别运营商定制版
	carrier = ""
	for c in ["chinatelecom", "chinaunicom", "chinamobile"]:
		if c in filename:
			carrier = c
			break
	target_branch = None
	target_branch_idx = None
	# 优先精确匹配分支：同 code 下按版本类型区分
	for idx, branch in enumerate(devdata.get("branches", [])):
		if branch.get("code") != code:
			continue
		branch_name = branch.get("branch", "")
		carriers = branch.get("carrier", [])
		has_carrier = any(c and c != "" for c in carriers)
		# 开发版版本 → 匹配 Dev 分支
		if is_dev and branch_name == "Dev":
			target_branch = branch
			target_branch_idx = idx
			break
		# 大陆稳定版 → 匹配正式版分支（运营商版优先匹配对应运营商分支）
		if is_cn_stable and branch_name in ("CnOO", "CnOB"):
			if carrier and carrier in carriers:
				target_branch = branch
				target_branch_idx = idx
				break
			if not carrier and not has_carrier:
				target_branch = branch
				target_branch_idx = idx
				break
	# 回退：按 code 匹配第一个分支（保持原有行为）
	if target_branch is None:
		for idx, branch in enumerate(devdata.get("branches", [])):
			if branch.get("code") == code:
				target_branch = branch
				target_branch_idx = idx
				break
	# 回退：code 在 JSON 中不存在（如库中的 cetus_pre 与 JSON 中的 cetus 命名差异）时按 ROM 标签匹配分支
	if target_branch is None and tag:
		for idx, branch in enumerate(devdata.get("branches", [])):
			if branch.get("branch") == tag:
				target_branch = branch
				target_branch_idx = idx
				break
	if target_branch is None:
		print(f"未找到匹配分支，ROM: {filename}")
		return devdata
	# 处理 ROM 数据
	links = target_branch.get("links", [])
	# 检查版本是否已存在
	existing_index = -1
	for i, link in enumerate(links):
		if link.get("miui") == version:
			existing_index = i
			break
	if existing_index != -1:
		# 更新现有版本
		link_data = links[existing_index]
		updated = False
		if filetype == "recovery" and link_data.get("recovery") != filename:
			link_data["recovery"] = filename
			updated = True
		elif filetype == "fastboot" and link_data.get("fastboot") != filename:
			link_data["fastboot"] = filename
			updated = True
		if not updated:
			print(f"ROM 数据已完整: {version}")
		
		# 更新分支的 links
		devdata["branches"][target_branch_idx]["links"] = links
		# 保存更新后的 JSON
		device_file = get_platform_path(f"public/MRData/data/devices/{device}.json")
		try:
			with open(device_file, 'w', encoding='utf-8') as f:
				json.dump(devdata, f, ensure_ascii=False, indent=2)
			print(f"ROM 已成功更新到 {device}.json")
		except Exception as e:
			print(f"保存文件错误: {e}")
		return devdata

	# 创建新 ROM 条目
	new_link = {
		"miui": version,
		"android": android,
		"recovery": filename if filetype == "recovery" else "",
		"fastboot": filename if filetype == "fastboot" else "",
		"release": get_time(form_url(filename, version))
	}
	# 添加到 links 列表
	links.append(new_link)
	# 按Android版本和MIUI版本降序排序（Android优先，MIUI次之）
	links.sort(key=lambda x: (float(x.get("android", 0)), parse_version(x.get("miui"))), reverse=True)
	# 更新分支的 links
	devdata["branches"][target_branch_idx]["links"] = links
	# 保存更新后的 JSON
	device_file = get_platform_path(f"public/MRData/data/devices/{device}.json")
	try:
		with open(device_file, 'w', encoding='utf-8') as f:
			json.dump(devdata, f, ensure_ascii=False, indent=2)
		print(f"ROM 已成功添加到 {device}.json")
	except Exception as e:
		print(f"保存文件错误: {e}")
	return devdata

def read_json_file(device):
	"""读取设备的 JSON 文件"""
	device_file = get_platform_path(f"public/MRData/data/devices/{device}.json")
	try:
		with open(device_file, 'r', encoding='utf-8') as f:
			return json.load(f)
	except Exception as e:
		print(f"读取文件错误: {e}")
		return None

def write_json_file(device, data):
	"""写入设备的 JSON 文件"""
	device_file = get_platform_path(f"public/MRData/data/devices/{device}.json")
	try:
		with open(device_file, 'w', encoding='utf-8') as f:
			json.dump(data, f, ensure_ascii=False, indent=2)
		print(f"文件已成功写入: {device}.json")
		return True
	except Exception as e:
		print(f"写入文件错误: {e}")
		return False

def extract_build_date_from_filename(filename):
	"""从ROM包文件名中提取ROM打包日期（注意：这不是安全补丁日期）
	
	Args:
		filename: ROM包文件名
		
	Returns:
		打包日期字符串 (YYYY-MM-DD 格式)，如果无法提取则返回None
	"""
	# 线刷包格式1: CODE-images-VERSION-TYPE-DATE-ANDROID-REGION-HASH.tgz
	# 例: arctic_eea_global-images-OS3.0.6.0.WBVEUXM-user-20260409.0000.00-16.0-eea-8581295ba6.tgz
	pattern1 = r'-(\d{8}\.\d{6})-'
	match = re.search(pattern1, filename)
	if match:
		date_str = match.group(1)[:8]  # 提取 YYYYMMDD 部分
		try:
			date_obj = datetime.strptime(date_str, '%Y%m%d')
			return date_obj.strftime('%Y-%m-%d')
		except ValueError:
			pass
	
	# 线刷包格式2: CODE_images_VERSION_DATE_ANDROID_REGION_HASH.tgz
	# 例: taiko_images_OS3.0.303.0.WOVCNXM_20260416.0000.00_16.0_cn_251b6f1689.tgz
	pattern2 = r'_(\d{8}\.\d{6})_'
	match = re.search(pattern2, filename)
	if match:
		date_str = match.group(1)[:8]  # 提取 YYYYMMDD 部分
		try:
			date_obj = datetime.strptime(date_str, '%Y%m%d')
			return date_obj.strftime('%Y-%m-%d')
		except ValueError:
			pass
	
	# 线刷包格式3: CODE_images_VERSION_DATE_ANDROID_REGION_CARRIER_HASH.tgz (运营商定制版)
	pattern3 = r'_(\d{8})\.(\d{2})(\d{2})(\d{2})_'
	match = re.search(pattern3, filename)
	if match:
		date_str = match.group(1)
		try:
			date_obj = datetime.strptime(date_str, '%Y%m%d')
			return date_obj.strftime('%Y-%m-%d')
		except ValueError:
			pass
	
	# 检测单独的日期字符串 (YYYYMMDD 格式)
	pattern4 = r'(\d{8})'
	match = re.search(pattern4, filename)
	if match:
		date_str = match.group(1)
		# 验证是否是合理的日期范围 (2010-2030)
		if 20100101 <= int(date_str) <= 20301231:
			try:
				date_obj = datetime.strptime(date_str, '%Y%m%d')
				return date_obj.strftime('%Y-%m-%d')
			except ValueError:
				pass
	
	return None

METADATA_PATH = "META-INF/com/android/metadata"
METADATA_PB_PATH = "META-INF/com/android/metadata.pb"
END_BYTES_SIZE = 4096
LOCAL_HEADER_SIZE = 256
TIMEOUT_MS = 20000

# ZIP 签名常量
CENSIG = 0x02014b50  # "PK\001\002" - Central directory file header signature
LOCSIG = 0x04034b50  # "PK\003\004" - Local file header signature
ENDSIG = 0x06054b50  # "PK\005\006" - End of central directory record signature
ENDHDR = 22          # Minimum size of end of central directory record
ZIP64_ENDSIG = 0x06064b50  # "PK\006\006" - Zip64 end of central directory record signature
ZIP64_LOCSIG = 0x07064b50  # "PK\006\007" - Zip64 end of central directory locator signature
ZIP64_LOCHDR = 20    # Size of Zip64 end of central directory locator
ZIP64_MAGICVAL = 0xFFFFFFFF  # Marker for Zip64 fields


class CdEntry:
    """ZIP 中央目录条目"""
    def __init__(self, file_name, local_header_offset, compressed_size, uncompressed_size, method):
        self.file_name = file_name
        self.local_header_offset = local_header_offset
        self.compressed_size = compressed_size
        self.uncompressed_size = uncompressed_size
        self.method = method  # 0 = 未压缩, 8 = DEFLATE


def read_int_le(data, offset):
    """从字节数组中读取小端序整数"""
    return struct.unpack('<I', data[offset:offset+4])[0]


def read_short_le(data, offset):
    """从字节数组中读取小端序短整数"""
    return struct.unpack('<H', data[offset:offset+2])[0]


def read_long_le(data, offset):
    """从字节数组中读取小端序长整数"""
    return struct.unpack('<Q', data[offset:offset+8])[0]


def locate_central_directory(bytes_data, file_length):
    """定位 ZIP 中央目录的位置和大小"""
    search_start_pos = len(bytes_data) - ENDHDR
    cen_size = -1
    cen_offset = -1

    for current_scan_pos in range(search_start_pos, -1, -1):
        if current_scan_pos + 4 > len(bytes_data):
            continue
        
        signature = read_int_le(bytes_data, current_scan_pos)
        if signature == ENDSIG:
            cen_dir_offset_field_pos = current_scan_pos + 16
            cen_dir_size_field_pos = current_scan_pos + 12

            offset_of_central_dir = read_int_le(bytes_data, cen_dir_offset_field_pos) & 0xFFFFFFFF
            size_of_central_dir = read_int_le(bytes_data, cen_dir_size_field_pos) & 0xFFFFFFFF

            if offset_of_central_dir == ZIP64_MAGICVAL or size_of_central_dir == ZIP64_MAGICVAL:
                # 需要处理 ZIP64 格式
                zip64_locator_pos = current_scan_pos - ZIP64_LOCHDR
                if zip64_locator_pos >= 0 and zip64_locator_pos + 4 <= len(bytes_data):
                    if read_int_le(bytes_data, zip64_locator_pos) == ZIP64_LOCSIG:
                        zip64_eocd_record_offset_in_file = read_long_le(bytes_data, zip64_locator_pos + 8)
                        zip64_eocd_record_offset_in_buffer = len(bytes_data) - int(file_length - zip64_eocd_record_offset_in_file)
                        
                        if (zip64_eocd_record_offset_in_buffer >= 0 and
                            zip64_eocd_record_offset_in_buffer + 56 <= len(bytes_data) and
                            read_int_le(bytes_data, zip64_eocd_record_offset_in_buffer) == ZIP64_ENDSIG):
                            
                            cen_size = read_long_le(bytes_data, zip64_eocd_record_offset_in_buffer + 40)
                            cen_offset = read_long_le(bytes_data, zip64_eocd_record_offset_in_buffer + 48)
                            break
            else:
                cen_size = size_of_central_dir
                cen_offset = offset_of_central_dir
                break

    return cen_offset, cen_size


def locate_entries(central_directory_bytes, file_names):
    """在中央目录中查找指定的文件条目"""
    results = {}
    pos = 0
    bytes_data = central_directory_bytes
    
    while pos + 46 <= len(bytes_data):
        signature = read_int_le(bytes_data, pos)
        if signature != CENSIG:
            break

        method = read_short_le(bytes_data, pos + 10) & 0xFFFF
        compressed_size = read_int_le(bytes_data, pos + 20) & 0xFFFFFFFF
        uncompressed_size = read_int_le(bytes_data, pos + 24) & 0xFFFFFFFF
        file_name_length = read_short_le(bytes_data, pos + 28) & 0xFFFF
        extra_field_length = read_short_le(bytes_data, pos + 30) & 0xFFFF
        file_comment_length = read_short_le(bytes_data, pos + 32) & 0xFFFF
        local_header_offset = read_int_le(bytes_data, pos + 42) & 0xFFFFFFFF

        file_name_start_pos = pos + 46
        if file_name_start_pos + file_name_length > len(bytes_data):
            break

        current_file_name = bytes_data[file_name_start_pos:file_name_start_pos+file_name_length].decode('utf-8', errors='ignore')
        
        if current_file_name in file_names:
            results[current_file_name] = CdEntry(
                file_name=current_file_name,
                local_header_offset=local_header_offset,
                compressed_size=compressed_size,
                uncompressed_size=uncompressed_size,
                method=method
            )
            if len(results) == len(file_names):
                break

        pos = file_name_start_pos + file_name_length + extra_field_length + file_comment_length

    return results


def locate_local_file_offset(local_header_bytes):
    """定位本地文件头中的实际数据偏移"""
    if len(local_header_bytes) < 4:
        return -1
    
    signature = read_int_le(local_header_bytes, 0)
    if signature == LOCSIG:
        file_name_length = read_short_le(local_header_bytes, 26) & 0xFFFF
        extra_field_length = read_short_le(local_header_bytes, 28) & 0xFFFF
        return 30 + file_name_length + extra_field_length
    return -1


def read_range(url, start, size, timeout=20):
    """通过 HTTP Range 请求读取文件的指定字节范围"""
    if size <= 0 or start < 0:
        return None

    try:
        session = requests.Session()
        retry = Retry(connect=3, backoff_factor=1)
        adapter = HTTPAdapter(max_retries=retry)
        session.mount('http://', adapter)
        session.mount('https://', adapter)

        headers = {'Range': f'bytes={start}-{start + size - 1}'}
        response = session.get(url, headers=headers, timeout=timeout)
        
        if response.status_code not in (200, 206):
            return None
        
        content = response.content
        if len(content) < size:
            return None
        
        return content[:size] if len(content) > size else content
        
    except Exception as e:
        print(f"读取范围失败: {e}")
        return None


def get_file_length(url, timeout=20):
    """获取远程文件的大小"""
    try:
        session = requests.Session()
        retry = Retry(connect=3, backoff_factor=1)
        adapter = HTTPAdapter(max_retries=retry)
        session.mount('http://', adapter)
        session.mount('https://', adapter)

        response = session.head(url, headers={'Range': 'bytes=0-0'}, timeout=timeout)
        
        if 'Content-Range' in response.headers:
            content_range = response.headers['Content-Range']
            parts = content_range.split('/')
            if len(parts) > 1:
                file_len = int(parts[1])
                if file_len > 0:
                    return file_len
        
        if 'Content-Length' in response.headers:
            file_len = int(response.headers['Content-Length'])
            if file_len > 0:
                return file_len

        return None
        
    except Exception as e:
        print(f"获取文件长度失败: {e}")
        return None


def read_entry_bytes(url, entry, file_length, timeout=20):
    """读取指定条目的数据内容"""
    header_offset = entry.local_header_offset
    
    if header_offset < 0 or header_offset >= file_length:
        return None

    max_local_header_read = min(file_length - header_offset, LOCAL_HEADER_SIZE)
    if max_local_header_read < 30:
        return None

    local_header_bytes = read_range(url, header_offset, int(max_local_header_read), timeout)
    if local_header_bytes is None:
        return None

    internal_offset = locate_local_file_offset(local_header_bytes)
    if internal_offset < 0 or internal_offset > max_local_header_read:
        return None

    data_offset = header_offset + internal_offset
    size = entry.uncompressed_size
    
    if size < 0 or size > file_length or data_offset + size > file_length:
        return None

    return read_range(url, data_offset, int(size), timeout)


def parse_text_metadata(text):
    """解析文本格式的 metadata"""
    result = {
        'ota_type': 0,
        'pre': {},
        'post': {}
    }
    meta_map = {}
    
    for line in text.split('\n'):
        trimmed = line.strip()
        if not trimmed or trimmed.startswith('#'):
            continue
        idx = trimmed.find('=')
        if idx > 0:
            meta_map[trimmed[:idx]] = trimmed[idx+1:]

    # 解析 OTA 类型
    ota_type = meta_map.get('ota-type', '').upper()
    if ota_type == 'AB':
        result['ota_type'] = 1
    elif ota_type == 'BLOCK':
        result['ota_type'] = 2
    elif ota_type == 'BRICK':
        result['ota_type'] = 3
    else:
        result['ota_type'] = 0

    # 解析 pre 条件
    has_pre = any(k.startswith('pre-') for k in meta_map.keys())
    if has_pre:
        result['pre'] = {
            'device': meta_map.get('pre-device', '').split(','),
            'build': meta_map.get('pre-build', '').split(','),
            'build_incremental': meta_map.get('pre-build-incremental', '')
        }

    # 解析 post 条件（安全补丁信息）
    result['post'] = {
        'device': meta_map.get('post-device', '').split(','),
        'build': meta_map.get('post-build', '').split(','),
        'build_incremental': meta_map.get('post-build-incremental', ''),
        'timestamp': int(meta_map.get('post-timestamp', '0')),
        'sdk_level': meta_map.get('post-sdk-level', ''),
        'security_patch_level': meta_map.get('post-security-patch-level', '')
    }

    return result


def extract_ota_metadata(url,filetype, timeout=20):
		if filetype == 'recovery':
			try:
					# 1. 获取文件大小
					file_length = get_file_length(url, timeout)
					if file_length is None or file_length <= 0:
							print("无法获取文件长度")
							return None

					# 2. 读取文件末尾字节查找中央目录
					actual_end_size = min(file_length, END_BYTES_SIZE)
					end_bytes = read_range(url, file_length - actual_end_size, int(actual_end_size), timeout)
					if end_bytes is None:
							print("无法读取文件末尾字节")
							return None

					# 3. 定位中央目录
					cen_offset, cen_size = locate_central_directory(end_bytes, file_length)
					if cen_offset < 0 or cen_size <= 0 or cen_offset + cen_size > file_length:
							print("无法定位中央目录")
							return None

					# 4. 读取中央目录内容
					central_directory = read_range(url, cen_offset, int(cen_size), timeout)
					if central_directory is None:
							print("无法读取中央目录")
							return None

					# 5. 在中央目录中查找 metadata 文件
					entries = locate_entries(central_directory, {METADATA_PB_PATH, METADATA_PATH})

					# 6. 优先尝试读取 protobuf 格式的 metadata
					if METADATA_PB_PATH in entries:
							entry = entries[METADATA_PB_PATH]
							if entry.method == 0:  # 仅处理未压缩的文件
									pb_bytes = read_entry_bytes(url, entry, file_length, timeout)
									if pb_bytes is not None:
											# 这里可以添加 Protobuf 解析逻辑
											# 由于缺少 protobuf schema，暂时跳过
											pass

					# 7. 读取文本格式的 metadata
					if METADATA_PATH in entries:
							entry = entries[METADATA_PATH]
							if entry.method == 0:  # 仅处理未压缩的文件
									text_bytes = read_entry_bytes(url, entry, file_length, timeout)
									if text_bytes is not None:
											text = text_bytes.decode('utf-8', errors='ignore')
											if text:
													return parse_text_metadata(text)

					print("未找到 metadata 文件")
					return None

			except Exception as e:
					print(f"提取 metadata 失败: {e}")
					return None
		else:
			return None


def get_security_patch_from_ota_url(url,filetype, timeout=20):
		if filetype == 'recovery':
			metadata = extract_ota_metadata(url, timeout)
			if metadata and metadata.get('post'):
				asp = metadata['post'].get('security_patch_level')
				print(asp)
				return asp
			return None
		else:
			return None
