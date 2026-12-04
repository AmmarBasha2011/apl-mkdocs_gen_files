"""مولّد تلقائياً — مكتبة mkdocs_gen_files لـ APL.

مكتبة mkdocs_gen_files للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mkdocs_gen_files، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCS_GEN_FILES_FUNCS = {
    "مكدوكس_جين_فيليس_بلوجين_بلوجين_إعداد": "mkdocs_gen_files.plugin.PluginConfig",
    "مكدوكس_جين_فيليس_بلوجين_جين_فيليس_بلوجين": "mkdocs_gen_files.plugin.GenFilesPlugin",
    "مكدوكس_جين_فيليس_بلوجين_جين_فيليس_بلوجين_عند_باج_كونتينت": "mkdocs_gen_files.plugin.GenFilesPlugin.on_page_content",
    "مكدوكس_جين_فيليس_بلوجين_جين_فيليس_بلوجين_عند_بوست_بويلد": "mkdocs_gen_files.plugin.GenFilesPlugin.on_post_build",
    "مكدوكس_جين_فيليس_بلوجين_جين_فيليس_بلوجين_عند_فيليس": "mkdocs_gen_files.plugin.GenFilesPlugin.on_files",
    "مكدوكس_جين_فيليس_ناف_ناف": "mkdocs_gen_files.nav.Nav",
    "مكدوكس_جين_فيليس_ناف_ناف_بويلد_ليتيرات_ناف": "mkdocs_gen_files.nav.Nav.build_literate_nav",
    "مكدوكس_جين_فيليس_ناف_ناف_عناصر": "mkdocs_gen_files.nav.Nav.items",
    "مكدوكس_جين_فيليس_يديتور_فيليس_يديتور": "mkdocs_gen_files.editor.FilesEditor",
    "مكدوكس_جين_فيليس_يديتور_فيليس_يديتور_افتح": "mkdocs_gen_files.editor.FilesEditor.open",
    "مكدوكس_جين_فيليس_يديتور_فيليس_يديتور_ضبط_يديت_مسار": "mkdocs_gen_files.editor.FilesEditor.set_edit_path",
    "مكدوكس_جين_فيليس_يديتور_فيليس_يديتور_كورينت": "mkdocs_gen_files.editor.FilesEditor.current",
    "مكدوكس_جين_فيليس_يديتور_ملف_رتّب_مفتاح": "mkdocs_gen_files.editor.file_sort_key",
}

MKDOCS_GEN_FILES_CONSTS = {
    "مكدوكس_جين_فيليس_بلوجين_TYPE_تشيكينج": "mkdocs_gen_files.plugin.TYPE_CHECKING",
    "مكدوكس_جين_فيليس_يديتور_TYPE_تشيكينج": "mkdocs_gen_files.editor.TYPE_CHECKING",
}

IMPORT_MODULES = ['mkdocs_gen_files', 'mkdocs_gen_files.editor', 'mkdocs_gen_files.nav', 'mkdocs_gen_files.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:mkdocs_gen_files)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCS_GEN_FILES_HELP = [
    "# mkdocs_gen_files - مكتبة mkdocs_gen_files للغة APL",
]

_MKDOCS_GEN_FILES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdocs_gen_files_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOCS_GEN_FILES_CONSTS:
        return MKDOCS_GEN_FILES_CONSTS[word]
    if word in MKDOCS_GEN_FILES_FUNCS:
        return MKDOCS_GEN_FILES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOCS_GEN_FILES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOCS_GEN_FILES_TOKEN.sub(_mkdocs_gen_files_replace, text)
