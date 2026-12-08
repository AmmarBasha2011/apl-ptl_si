"""مولّد تلقائياً — مكتبة ptl_si لـ APL.

مكتبة ptl_si للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ptl_si، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PTL_SI_FUNCS = {
    "بتل_سي_PTL_SI_PTL_SI_OTL": "ptl_si.PTL_SI.PTL_SI_OTL",
    "بتل_سي_PTL_SI_PTL_SI_OTL_راندج": "ptl_si.PTL_SI.PTL_SI_OTL_randj",
    "بتل_سي_PTL_SI_PTL_SI_TF": "ptl_si.PTL_SI.PTL_SI_TF",
    "بتل_سي_PTL_SI_PTL_SI_TF_راندج": "ptl_si.PTL_SI.PTL_SI_TF_randj",
    "بتل_سي_PTL_SI_ديفيد_اند_كونكوير_OTL": "ptl_si.PTL_SI.divide_and_conquer_OTL",
    "بتل_سي_PTL_SI_ديفيد_اند_كونكوير_TF": "ptl_si.PTL_SI.divide_and_conquer_TF",
    "بتل_سي_ترانسفير_ليرنينج_هدر_ترانس_فوسيون": "ptl_si.transfer_learning_hdr.TransFusion",
    "بتل_سي_ترانسفير_ليرنينج_هدر_وراكل_ترانس_لاسو": "ptl_si.transfer_learning_hdr.OracleTransLasso",
    "بتل_سي_جين_بيانات_جينيرات_بيانات": "ptl_si.gen_data.generate_data",
    "بتل_سي_جين_بيانات_جينيرات_كويف": "ptl_si.gen_data.generate_coef",
    "بتل_سي_سوب_بروب_كالكولات_في_يوتا_كسي_زيتا": "ptl_si.sub_prob.calculate_phi_iota_xi_zeta",
    "بتل_سي_سوب_بروب_كالكولات_في_يوتا_كسي_زيتا_وتل": "ptl_si.sub_prob.calculate_phi_iota_xi_zeta_otl",
    "بتل_سي_سوب_بروب_كومبوت_زت": "ptl_si.sub_prob.compute_Zt",
    "بتل_سي_سوب_بروب_كومبوت_زف": "ptl_si.sub_prob.compute_Zv",
    "بتل_سي_سوب_بروب_كومبوت_زو": "ptl_si.sub_prob.compute_Zu",
    "بتل_سي_سوب_بروب_كومبوت_زو_وتل": "ptl_si.sub_prob.compute_Zu_otl",
    "بتل_سي_وتيلس_بيفوت": "ptl_si.utils.pivot",
    "بتل_سي_وتيلس_تشيك_KKT_ثيتا": "ptl_si.utils.check_KKT_theta",
    "بتل_سي_وتيلس_تشيك_KKT_فرق": "ptl_si.utils.check_KKT_delta",
    "بتل_سي_وتيلس_تشيك_KKT_و": "ptl_si.utils.check_KKT_w",
    "بتل_سي_وتيلس_كالكولات_TN_ب_قيمة": "ptl_si.utils.calculate_TN_p_value",
    "بتل_سي_وتيلس_كالكولات_ا_ب": "ptl_si.utils.calculate_a_b",
    "بتل_سي_وتيلس_كومبوت_ادابتيف_ويغتس": "ptl_si.utils.compute_adaptive_weights",
    "بتل_سي_وتيلس_كونستروكت_B": "ptl_si.utils.construct_B",
    "بتل_سي_وتيلس_كونستروكت_P": "ptl_si.utils.construct_P",
    "بتل_سي_وتيلس_كونستروكت_Q": "ptl_si.utils.construct_Q",
    "بتل_سي_وتيلس_كونستروكت_X": "ptl_si.utils.construct_X",
    "بتل_سي_وتيلس_كونستروكت_بيتا_M_M_SM_مك": "ptl_si.utils.construct_betaM_M_SM_Mc",
    "بتل_سي_وتيلس_كونستروكت_تيست_ستاتيستيك": "ptl_si.utils.construct_test_statistic",
    "بتل_سي_وتيلس_كونستروكت_ثيتا_O_SO_O_XO_وك_X_وك": "ptl_si.utils.construct_thetaO_SO_O_XO_Oc_XOc",
    "بتل_سي_وتيلس_كونستروكت_ديتلا_L_SL_L_X0L_لك_X_0_لك": "ptl_si.utils.construct_detlaL_SL_L_X0L_Lc_X0Lc",
    "بتل_سي_وتيلس_كونستروكت_سيجما": "ptl_si.utils.construct_Sigma",
    "بتل_سي_وتيلس_كونستروكت_و_O_SO_O_XIO_وك_XI_وك": "ptl_si.utils.construct_wO_SO_O_XIO_Oc_XIOc",
    "بتل_سي_وتيلس_ميرج_ينتيرفالس": "ptl_si.utils.merge_intervals",
}

PTL_SI_CONSTS = {
}

IMPORT_MODULES = ['ptl_si', 'ptl_si.PTL_SI', 'ptl_si.gen_data', 'ptl_si.sub_prob', 'ptl_si.transfer_learning_hdr', 'ptl_si.utils']
IMPORT_CHECK = r"(?<![\w.])(?:ptl_si)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PTL_SI_HELP = [
    "# ptl_si - مكتبة ptl_si للغة APL",
]

_PTL_SI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ptl_si_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PTL_SI_CONSTS:
        return PTL_SI_CONSTS[word]
    if word in PTL_SI_FUNCS:
        return PTL_SI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PTL_SI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PTL_SI_TOKEN.sub(_ptl_si_replace, text)
