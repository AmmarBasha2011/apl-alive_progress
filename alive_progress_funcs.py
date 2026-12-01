"""مولّد تلقائياً — مكتبة alive_progress لـ APL.

أشرطة التقدم.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية alive_progress، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALIVE_PROGRESS_FUNCS = {
    "شريط_حي_انيماتيونس_بارس_انيمات": "alive_progress.animations.bars.animate",
    "شريط_حي_انيماتيونس_بارس_بار_ريبر": "alive_progress.animations.bars.bar_repr",
    "شريط_حي_انيماتيونس_بارس_بار_فاكتوري": "alive_progress.animations.bars.bar_factory",
    "شريط_حي_انيماتيونس_بارس_بار_كونترولير": "alive_progress.animations.bars.bar_controller",
    "شريط_حي_انيماتيونس_بارس_تشيك": "alive_progress.animations.bars.check",
    "شريط_حي_انيماتيونس_بارس_ريندير_بيانات": "alive_progress.animations.bars.render_data",
    "شريط_حي_انيماتيونس_بارس_سبيك_بيانات": "alive_progress.animations.bars.spec_data",
    "شريط_حي_انيماتيونس_بارس_فورمات_كوديبوينتس": "alive_progress.animations.bars.format_codepoints",
    "شريط_حي_انيماتيونس_سبينير_كومبيلير_ابلي_يكسترا_كوماندس": "alive_progress.animations.spinner_compiler.apply_extra_commands",
    "شريط_حي_انيماتيونس_سبينير_كومبيلير_انيمات": "alive_progress.animations.spinner_compiler.animate",
    "شريط_حي_انيماتيونس_سبينير_كومبيلير_باوس": "alive_progress.animations.spinner_compiler.pause",
    "شريط_حي_انيماتيونس_سبينير_كومبيلير_باونك": "alive_progress.animations.spinner_compiler.bounce",
    "شريط_حي_انيماتيونس_سبينير_كومبيلير_بدّل": "alive_progress.animations.spinner_compiler.transpose",
    "شريط_حي_انيماتيونس_سبينير_كومبيلير_تشيك": "alive_progress.animations.spinner_compiler.check",
    "شريط_حي_انيماتيونس_سبينير_كومبيلير_راندوميز": "alive_progress.animations.spinner_compiler.randomize",
    "شريط_حي_انيماتيونس_سبينير_كومبيلير_ريبلاك": "alive_progress.animations.spinner_compiler.replace",
    "شريط_حي_انيماتيونس_سبينير_كومبيلير_ريشاب": "alive_progress.animations.spinner_compiler.reshape",
    "شريط_حي_انيماتيونس_سبينير_كومبيلير_ريندير_بيانات": "alive_progress.animations.spinner_compiler.render_data",
    "شريط_حي_انيماتيونس_سبينير_كومبيلير_سبيك_بيانات": "alive_progress.animations.spinner_compiler.spec_data",
    "شريط_حي_انيماتيونس_سبينير_كومبيلير_سبينير_رونير_فاكتوري": "alive_progress.animations.spinner_compiler.spinner_runner_factory",
    "شريط_حي_انيماتيونس_سبينير_كومبيلير_سبينير_كومبيلير": "alive_progress.animations.spinner_compiler.spinner_compiler",
    "شريط_حي_انيماتيونس_سبينير_كومبيلير_سبينير_كونترولير": "alive_progress.animations.spinner_compiler.spinner_controller",
    "شريط_حي_انيماتيونس_سبينير_كومبيلير_سيكوينتيال": "alive_progress.animations.spinner_compiler.sequential",
    "شريط_حي_انيماتيونس_سبينير_كومبيلير_فورمات_كوديبوينتس": "alive_progress.animations.spinner_compiler.format_codepoints",
    "شريط_حي_انيماتيونس_سبينير_كومبيلير_يكسترا_كوماند": "alive_progress.animations.spinner_compiler.extra_command",
    "شريط_حي_انيماتيونس_سبينيرس_الونجسيد_سبينير_فاكتوري": "alive_progress.animations.spinners.alongside_spinner_factory",
    "شريط_حي_انيماتيونس_سبينيرس_باونسينج_سبينير_فاكتوري": "alive_progress.animations.spinners.bouncing_spinner_factory",
    "شريط_حي_انيماتيونس_سبينيرس_ديليد_سبينير_فاكتوري": "alive_progress.animations.spinners.delayed_spinner_factory",
    "شريط_حي_انيماتيونس_سبينيرس_سكرولينج_سبينير_فاكتوري": "alive_progress.animations.spinners.scrolling_spinner_factory",
    "شريط_حي_انيماتيونس_سبينيرس_سيكوينتيال_سبينير_فاكتوري": "alive_progress.animations.spinners.sequential_spinner_factory",
    "شريط_حي_انيماتيونس_سبينيرس_فرام_سبينير_فاكتوري": "alive_progress.animations.spinners.frame_spinner_factory",
    "شريط_حي_انيماتيونس_وتيلس_بورديريد": "alive_progress.animations.utils.bordered",
    "شريط_حي_انيماتيونس_وتيلس_توافيق": "alive_progress.animations.utils.combinations",
    "شريط_حي_انيماتيونس_وتيلس_راوند_يفين": "alive_progress.animations.utils.round_even",
    "شريط_حي_انيماتيونس_وتيلس_سبريد_ويغتيد": "alive_progress.animations.utils.spread_weighted",
    "شريط_حي_انيماتيونس_وتيلس_سبينير_بلير": "alive_progress.animations.utils.spinner_player",
    "شريط_حي_انيماتيونس_وتيلس_ستاتيك_منزلق_نافذة": "alive_progress.animations.utils.static_sliding_window",
    "شريط_حي_انيماتيونس_وتيلس_فيكس_سيجناتور": "alive_progress.animations.utils.fix_signature",
    "شريط_حي_انيماتيونس_وتيلس_قسّم_خيارات": "alive_progress.animations.utils.split_options",
    "شريط_حي_انيماتيونس_وتيلس_وفيرلي_منزلق_نافذة": "alive_progress.animations.utils.overlay_sliding_window",
    "شريط_حي_انيماتيونس_وتيلس_يكستراكت_فيل_جرافيميس": "alive_progress.animations.utils.extract_fill_graphemes",
    "شريط_حي_تولس_ديمو_تيتل": "alive_progress.tools.demo.title",
    "شريط_حي_تولس_ديمو_ديمو": "alive_progress.tools.demo.demo",
    "شريط_حي_تولس_ديمو_كاس": "alive_progress.tools.demo.Case",
    "شريط_حي_تولس_ريبل_برينت_تشارس": "alive_progress.tools.repl.print_chars",
    "شريط_حي_تولس_سامبلينج_وفيرهيد": "alive_progress.tools.sampling.overhead",
    "شريط_حي_تولس_سامبلينج_وفيرهيد_سامبلينج": "alive_progress.tools.sampling.overhead_sampling",
    "شريط_حي_تولس_وتيلس_تولكيت": "alive_progress.tools.utils.toolkit",
    "شريط_حي_تولس_ونيكود_بريكس_جد_جراوبس": "alive_progress.tools.unicode_breaks.find_groups",
    "شريط_حي_تولس_ونيكود_بريكس_فاليدات_ونيكود_بريكس": "alive_progress.tools.unicode_breaks.validate_unicode_breaks",
    "شريط_حي_ستيليس_يكسهيبيت_شو": "alive_progress.styles.exhibit.Show",
    "شريط_حي_ستيليس_يكسهيبيت_شو_بارس": "alive_progress.styles.exhibit.show_bars",
    "شريط_حي_ستيليس_يكسهيبيت_شو_ثيميس": "alive_progress.styles.exhibit.show_themes",
    "شريط_حي_ستيليس_يكسهيبيت_شو_سبينيرس": "alive_progress.styles.exhibit.show_spinners",
    "شريط_حي_ستيليس_يكسهيبيت_شوتيم": "alive_progress.styles.exhibit.showtime",
    "شريط_حي_ستيليس_يكسهيبيت_معلومات": "alive_progress.styles.exhibit.Info",
    "شريط_حي_ستيليس_يكسهيبيت_يكسهيبيت_بار": "alive_progress.styles.exhibit.exhibit_bar",
    "شريط_حي_ستيليس_يكسهيبيت_يكسهيبيت_سبينير": "alive_progress.styles.exhibit.exhibit_spinner",
    "شريط_حي_كور_بروجريس_اليف_بار": "alive_progress.core.progress.alive_bar",
    "شريط_حي_كور_بروجريس_اليف_يت": "alive_progress.core.progress.alive_it",
    "شريط_حي_كور_كاليبراتيون_كاليبراتيد_فبس": "alive_progress.core.calibration.calibrated_fps",
    "شريط_حي_كور_كاليبراتيون_كوستوم_فبس": "alive_progress.core.calibration.custom_fps",
    "شريط_حي_كور_كونفيجوراتيون_إعداد": "alive_progress.core.configuration.Config",
    "شريط_حي_كور_كونفيجوراتيون_إنشاء_إعداد": "alive_progress.core.configuration.create_config",
    "شريط_حي_كور_هوك_ماناجير_أساس_هوك": "alive_progress.core.hook_manager.BaseHook",
    "شريط_حي_كور_هوك_ماناجير_باسثراوغ_هوك_ماناجير": "alive_progress.core.hook_manager.passthrough_hook_manager",
    "شريط_حي_كور_هوك_ماناجير_بوفيريد_هوك_ماناجير": "alive_progress.core.hook_manager.buffered_hook_manager",
    "شريط_حي_كور_هوك_ماناجير_جين_هيدير": "alive_progress.core.hook_manager.gen_header",
    "شريط_حي_وتيلس_تيرمينال_تي_جديد": "alive_progress.utils.terminal.tty.new",
    "شريط_حي_وتيلس_تيرمينال_جلب_تيرم": "alive_progress.utils.terminal.get_term",
    "شريط_حي_وتيلس_تيرمينال_جلب_فويد": "alive_progress.utils.terminal.get_void",
    "شريط_حي_وتيلس_تيرمينال_جوبيتير_جلب_فروم": "alive_progress.utils.terminal.jupyter.get_from",
    "شريط_حي_وتيلس_تيرمينال_فويد_اكتب": "alive_progress.utils.terminal.void.write",
    "شريط_حي_وتيلس_تيرمينال_فويد_فاكتوري_كورسور_وب": "alive_progress.utils.terminal.void.factory_cursor_up",
    "شريط_حي_وتيلس_تيرمينال_فويد_فلوش": "alive_progress.utils.terminal.void.flush",
    "شريط_حي_وتيلس_تيرمينال_فويد_كولس": "alive_progress.utils.terminal.void.cols",
    "شريط_حي_وتيلس_تيرمينال_نون_تي_جلب_فروم": "alive_progress.utils.terminal.non_tty.get_from",
    "شريط_حي_وتيلس_تيمينج_جين_سيمبل_أسّي_سموثينج": "alive_progress.utils.timing.gen_simple_exponential_smoothing",
    "شريط_حي_وتيلس_تيمينج_فن_سيمبل_يتا": "alive_progress.utils.timing.fn_simple_eta",
    "شريط_حي_وتيلس_تيمينج_وقت_ديسبلي": "alive_progress.utils.timing.TimeDisplay",
    "شريط_حي_وتيلس_تيمينج_وقت_ديسبلي_2": "alive_progress.utils.timing.time_display",
    "شريط_حي_وتيلس_تيمينج_يتا_نص": "alive_progress.utils.timing.eta_text",
    "شريط_حي_وتيلس_سانيتيز": "alive_progress.utils.sanitize",
    "شريط_حي_وتيلس_سيلس_إلى_سيلس": "alive_progress.utils.cells.to_cells",
    "شريط_حي_وتيلس_سيلس_اربط_سيلس": "alive_progress.utils.cells.join_cells",
    "شريط_حي_وتيلس_سيلس_برينت_سيلس": "alive_progress.utils.cells.print_cells",
    "شريط_حي_وتيلس_سيلس_ستريب_ماركس": "alive_progress.utils.cells.strip_marks",
    "شريط_حي_وتيلس_سيلس_فيكس_سيلس": "alive_progress.utils.cells.fix_cells",
    "شريط_حي_وتيلس_سيلس_قسّم_جرافيميس": "alive_progress.utils.cells.split_graphemes",
    "شريط_حي_وتيلس_سيلس_كومبين_سيلس": "alive_progress.utils.cells.combine_cells",
    "شريط_حي_وتيلس_سيلس_مارك_جرافيميس": "alive_progress.utils.cells.mark_graphemes",
    "شريط_حي_وتيلس_سيلس_هل_ويد": "alive_progress.utils.cells.is_wide",
    "شريط_حي_وتيلس_سيلس_يملك_ويد": "alive_progress.utils.cells.has_wide",
    "شريط_حي_وتيلس_كولورس_كولور_فاكتوري": "alive_progress.utils.colors.color_factory",
}

ALIVE_PROGRESS_CONSTS = {
    "شريط_حي_انيماتيونس_بارس_VS_15": "alive_progress.animations.bars.VS_15",
    "شريط_حي_تولس_ونيكود_بريكس_CACHE": "alive_progress.tools.unicode_breaks.CACHE",
    "شريط_حي_كور_هوك_ماناجير_ينكودينج": "alive_progress.core.hook_manager.ENCODING",
    "شريط_حي_وتيلس_سيلس_VS_15": "alive_progress.utils.cells.VS_15",
}

IMPORT_MODULES = ['alive_progress', 'alive_progress.animations.bars', 'alive_progress.animations.spinner_compiler', 'alive_progress.animations.spinners', 'alive_progress.animations.utils', 'alive_progress.core.calibration', 'alive_progress.core.configuration', 'alive_progress.core.hook_manager', 'alive_progress.core.progress', 'alive_progress.styles.exhibit', 'alive_progress.tools.demo', 'alive_progress.tools.repl', 'alive_progress.tools.sampling', 'alive_progress.tools.unicode_breaks', 'alive_progress.tools.utils', 'alive_progress.utils', 'alive_progress.utils.cells', 'alive_progress.utils.colors', 'alive_progress.utils.terminal', 'alive_progress.utils.terminal.jupyter', 'alive_progress.utils.terminal.non_tty', 'alive_progress.utils.terminal.tty', 'alive_progress.utils.terminal.void', 'alive_progress.utils.timing']
IMPORT_CHECK = r"(?<![\w.])(?:alive_progress)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALIVE_PROGRESS_HELP = [
    "# alive_progress - أشرطة التقدم",
]

_ALIVE_PROGRESS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _alive_progress_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALIVE_PROGRESS_CONSTS:
        return ALIVE_PROGRESS_CONSTS[word]
    if word in ALIVE_PROGRESS_FUNCS:
        return ALIVE_PROGRESS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALIVE_PROGRESS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALIVE_PROGRESS_TOKEN.sub(_alive_progress_replace, text)
