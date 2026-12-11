"""مولّد تلقائياً — مكتبة cdk_gitlab_runner لـ APL.

مكتبة cdk_gitlab_runner للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cdk_gitlab_runner، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CDK_GITLAB_RUNNER_FUNCS = {
    "كدك_جيتلاب_رونير_جيتلاب_رونير_اوتوسكالينج": "cdk_gitlab_runner.GitlabRunnerAutoscaling",
    "كدك_جيتلاب_رونير_جيتلاب_رونير_اوتوسكالينج_إنشاء_وسير_بيانات": "cdk_gitlab_runner.GitlabRunnerAutoscaling.create_user_data",
    "كدك_جيتلاب_رونير_جيتلاب_رونير_اوتوسكالينج_بروبس": "cdk_gitlab_runner.GitlabRunnerAutoscalingProps",
    "كدك_جيتلاب_رونير_جيتلاب_كونتينير_رونير": "cdk_gitlab_runner.GitlabContainerRunner",
    "كدك_جيتلاب_رونير_جيتلاب_كونتينير_رونير_إنشاء_وسير_بيانات": "cdk_gitlab_runner.GitlabContainerRunner.create_user_data",
    "كدك_جيتلاب_رونير_جيتلاب_كونتينير_رونير_انتهاء_بعد": "cdk_gitlab_runner.GitlabContainerRunner.expire_after",
    "كدك_جيتلاب_رونير_جيتلاب_كونتينير_رونير_بروبس": "cdk_gitlab_runner.GitlabContainerRunnerProps",
    "كدك_جيتلاب_رونير_دوكير_فولوميس": "cdk_gitlab_runner.DockerVolumes",
    "كدك_جيتلاب_رونير_ينستانك_ينتيروبتيون_بيهافيور": "cdk_gitlab_runner.InstanceInterruptionBehavior",
}

CDK_GITLAB_RUNNER_CONSTS = {
}

IMPORT_MODULES = ['cdk_gitlab_runner']
IMPORT_CHECK = r"(?<![\w.])(?:cdk_gitlab_runner)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CDK_GITLAB_RUNNER_HELP = [
    "# cdk_gitlab_runner - مكتبة cdk_gitlab_runner للغة APL",
]

_CDK_GITLAB_RUNNER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cdk_gitlab_runner_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CDK_GITLAB_RUNNER_CONSTS:
        return CDK_GITLAB_RUNNER_CONSTS[word]
    if word in CDK_GITLAB_RUNNER_FUNCS:
        return CDK_GITLAB_RUNNER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CDK_GITLAB_RUNNER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CDK_GITLAB_RUNNER_TOKEN.sub(_cdk_gitlab_runner_replace, text)
