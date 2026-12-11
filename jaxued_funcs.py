"""مولّد تلقائياً — مكتبة jaxued لـ APL.

مكتبة jaxued للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jaxued، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JAXUED_FUNCS = {
    "جاكسويد_ليفيل_سامبلير_سامبلير": "jaxued.level_sampler.Sampler",
    "جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير": "jaxued.level_sampler.LevelSampler",
    "جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_أدرج": "jaxued.level_sampler.LevelSampler.insert",
    "جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_أدرج_باتش": "jaxued.level_sampler.LevelSampler.insert_batch",
    "جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_جد": "jaxued.level_sampler.LevelSampler.find",
    "جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_جلب_ليفيلس": "jaxued.level_sampler.LevelSampler.get_levels",
    "جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_جلب_ليفيلس_يكسترا": "jaxued.level_sampler.LevelSampler.get_levels_extra",
    "جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_حدّث": "jaxued.level_sampler.LevelSampler.update",
    "جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_حدّث_باتش": "jaxued.level_sampler.LevelSampler.update_batch",
    "جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_ستالينيس_ويغتس": "jaxued.level_sampler.LevelSampler.staleness_weights",
    "جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_سكور_ويغتس": "jaxued.level_sampler.LevelSampler.score_weights",
    "جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_عينة_ريبلي_ديسيسيون": "jaxued.level_sampler.LevelSampler.sample_replay_decision",
    "جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_عينة_ريبلي_ليفيل": "jaxued.level_sampler.LevelSampler.sample_replay_level",
    "جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_عينة_ريبلي_ليفيلس": "jaxued.level_sampler.LevelSampler.sample_replay_levels",
    "جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_فريشنيس_ويغتس": "jaxued.level_sampler.LevelSampler.freshness_weights",
    "جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_فلوش": "jaxued.level_sampler.LevelSampler.flush",
    "جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_ليفيل_ويغتس": "jaxued.level_sampler.LevelSampler.level_weights",
    "جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_ينيتياليز": "jaxued.level_sampler.LevelSampler.initialize",
    "جاكسويد_لينين_ريسيت_RNN": "jaxued.linen.ResetRNN",
    "جاكسويد_وتيلس_أقصى_مك": "jaxued.utils.max_mc",
    "جاكسويد_وتيلس_بوسيتيف_قيمة_لوس": "jaxued.utils.positive_value_loss",
    "جاكسويد_وتيلس_راكم_رولاوت_إحصاءات": "jaxued.utils.accumulate_rollout_stats",
    "جاكسويد_وتيلس_كومبوت_أقصى_ريتورنس": "jaxued.utils.compute_max_returns",
    "جاكسويد_وتيلس_كومبوت_أقصى_متوسط_ريتورنس_يبكاونت": "jaxued.utils.compute_max_mean_returns_epcount",
    "جاكسويد_ورابيرس_اوتوريبلي_اوتو_ريبلي_حالة": "jaxued.wrappers.autoreplay.AutoReplayState",
    "جاكسويد_ورابيرس_اوتوريبلي_اوتو_ريبلي_حالة_ريبلاك": "jaxued.wrappers.autoreplay.AutoReplayState.replace",
    "جاكسويد_ورابيرس_اوتوريبلي_اوتو_ريبلي_غلاف": "jaxued.wrappers.autoreplay.AutoReplayWrapper",
    "جاكسويد_ورابيرس_اوتوريبلي_اوتو_ريبلي_غلاف_اكتيون_سباك": "jaxued.wrappers.autoreplay.AutoReplayWrapper.action_space",
    "جاكسويد_ورابيرس_اوتوريبلي_اوتو_ريبلي_غلاف_ريسيت_ينف_إلى_ليفيل": "jaxued.wrappers.autoreplay.AutoReplayWrapper.reset_env_to_level",
    "جاكسويد_ورابيرس_اوتوريبلي_اوتو_ريبلي_غلاف_ستيب_ينف": "jaxued.wrappers.autoreplay.AutoReplayWrapper.step_env",
    "جاكسويد_ورابيرس_اوتوريسيت_اوتو_ريسيت_حالة": "jaxued.wrappers.autoreset.AutoResetState",
    "جاكسويد_ورابيرس_اوتوريسيت_اوتو_ريسيت_حالة_ريبلاك": "jaxued.wrappers.autoreset.AutoResetState.replace",
    "جاكسويد_ورابيرس_اوتوريسيت_اوتو_ريسيت_غلاف": "jaxued.wrappers.autoreset.AutoResetWrapper",
    "جاكسويد_ورابيرس_اوتوريسيت_اوتو_ريسيت_غلاف_اكتيون_سباك": "jaxued.wrappers.autoreset.AutoResetWrapper.action_space",
    "جاكسويد_ورابيرس_اوتوريسيت_اوتو_ريسيت_غلاف_ريسيت_ينف_إلى_ليفيل": "jaxued.wrappers.autoreset.AutoResetWrapper.reset_env_to_level",
    "جاكسويد_ورابيرس_اوتوريسيت_اوتو_ريسيت_غلاف_ستيب_ينف": "jaxued.wrappers.autoreset.AutoResetWrapper.step_env",
    "جاكسويد_ورابيرس_اوتوريسيت_اوتو_ريسيت_فينيت_حالة": "jaxued.wrappers.autoreset.AutoResetFiniteState",
    "جاكسويد_ورابيرس_اوتوريسيت_اوتو_ريسيت_فينيت_حالة_ريبلاك": "jaxued.wrappers.autoreset.AutoResetFiniteState.replace",
    "جاكسويد_ورابيرس_اوتوريسيت_اوتو_ريسيت_فينيت_غلاف": "jaxued.wrappers.autoreset.AutoResetFiniteWrapper",
    "جاكسويد_ورابيرس_اوتوريسيت_اوتو_ريسيت_فينيت_غلاف_اكتيون_سباك": "jaxued.wrappers.autoreset.AutoResetFiniteWrapper.action_space",
    "جاكسويد_ورابيرس_اوتوريسيت_اوتو_ريسيت_فينيت_غلاف_ريسيت_ينف_إلى_ليفيل": "jaxued.wrappers.autoreset.AutoResetFiniteWrapper.reset_env_to_level",
    "جاكسويد_ورابيرس_اوتوريسيت_اوتو_ريسيت_فينيت_غلاف_ستيب_ينف": "jaxued.wrappers.autoreset.AutoResetFiniteWrapper.step_env",
    "جاكسويد_ينفيرونمينتس_ماز_رينديرير_ماز_رينديرير": "jaxued.environments.maze.renderer.MazeRenderer",
    "جاكسويد_ينفيرونمينتس_ماز_رينديرير_ماز_رينديرير_ريندير_حالة": "jaxued.environments.maze.renderer.MazeRenderer.render_state",
    "جاكسويد_ينفيرونمينتس_ماز_رينديرير_ماز_رينديرير_ريندير_ليفيل": "jaxued.environments.maze.renderer.MazeRenderer.render_level",
    "جاكسويد_ينفيرونمينتس_ماز_ليفيل_ليفيل": "jaxued.environments.maze.level.Level",
    "جاكسويد_ينفيرونمينتس_ماز_ليفيل_ليفيل_إلى_نص": "jaxued.environments.maze.level.Level.to_str",
    "جاكسويد_ينفيرونمينتس_ماز_ليفيل_ليفيل_حشو_إلى_شاب": "jaxued.environments.maze.level.Level.pad_to_shape",
    "جاكسويد_ينفيرونمينتس_ماز_ليفيل_ليفيل_حمّل_بريفابس": "jaxued.environments.maze.level.Level.load_prefabs",
    "جاكسويد_ينفيرونمينتس_ماز_ليفيل_ليفيل_ريبلاك": "jaxued.environments.maze.level.Level.replace",
    "جاكسويد_ينفيرونمينتس_ماز_ليفيل_ليفيل_ستاك": "jaxued.environments.maze.level.Level.stack",
    "جاكسويد_ينفيرونمينتس_ماز_ليفيل_ليفيل_فروم_نص": "jaxued.environments.maze.level.Level.from_str",
    "جاكسويد_ينفيرونمينتس_ماز_ليفيل_ليفيل_هل_ويل_فورماتيد": "jaxued.environments.maze.level.Level.is_well_formatted",
    "جاكسويد_ينفيرونمينتس_ماز_وتيل_ماك_ليفيل_جينيراتور": "jaxued.environments.maze.util.make_level_generator",
    "جاكسويد_ينفيرونمينتس_ماز_وتيل_ماك_ليفيل_موتاتور": "jaxued.environments.maze.util.make_level_mutator",
    "جاكسويد_ينفيرونمينتس_ماز_وتيل_ماك_ليفيل_موتاتور_مينيماكس": "jaxued.environments.maze.util.make_level_mutator_minimax",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_اكتيونس": "jaxued.environments.maze.env.Actions",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_سولفيد_ماز_سولفيد": "jaxued.environments.maze.env_solved.MazeSolved",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_سولفيد_ماز_سولفيد_أدنى_ستيبس_إلى_جول": "jaxued.environments.maze.env_solved.MazeSolved.min_steps_to_goal",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_سولفيد_ماز_سولفيد_هل_سولفيبل": "jaxued.environments.maze.env_solved.MazeSolved.is_solveable",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_سولفيد_ماز_سولفيد_وبتيمال_قيمة": "jaxued.environments.maze.env_solved.MazeSolved.optimal_value",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_سولفيد_ماز_سولفيد_ينيت_حالة_فروم_ليفيل": "jaxued.environments.maze.env_solved.MazeSolved.init_state_from_level",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_سولفيد_ينف_حالة": "jaxued.environments.maze.env_solved.EnvState",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_سولفيد_ينف_حالة_ريبلاك": "jaxued.environments.maze.env_solved.EnvState.replace",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_ماز": "jaxued.environments.maze.env.Maze",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_ماز_اكتيون_سباك": "jaxued.environments.maze.env.Maze.action_space",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_ماز_جلب_وبس": "jaxued.environments.maze.env.Maze.get_obs",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_ماز_ريسيت_ينف_إلى_ليفيل": "jaxued.environments.maze.env.Maze.reset_env_to_level",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_ماز_ستيب_ينف": "jaxued.environments.maze.env.Maze.step_env",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_ماز_هل_تيرمينال": "jaxued.environments.maze.env.Maze.is_terminal",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_ماز_ينيت_حالة_فروم_ليفيل": "jaxued.environments.maze.env.Maze.init_state_from_level",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_ماك_ماز_طبّق": "jaxued.environments.maze.env.make_maze_map",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_وبسيرفاتيون": "jaxued.environments.maze.env.Observation",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_وبسيرفاتيون_ريبلاك": "jaxued.environments.maze.env.Observation.replace",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_يديتور_ماز_يديتور": "jaxued.environments.maze.env_editor.MazeEditor",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_يديتور_ماز_يديتور_اكتيون_سباك": "jaxued.environments.maze.env_editor.MazeEditor.action_space",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_يديتور_ماز_يديتور_جلب_وبس": "jaxued.environments.maze.env_editor.MazeEditor.get_obs",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_يديتور_ماز_يديتور_ريسيت_ينف_إلى_ليفيل": "jaxued.environments.maze.env_editor.MazeEditor.reset_env_to_level",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_يديتور_ماز_يديتور_ستيب_ينف": "jaxued.environments.maze.env_editor.MazeEditor.step_env",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_يديتور_ماز_يديتور_هل_تيرمينال": "jaxued.environments.maze.env_editor.MazeEditor.is_terminal",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_يديتور_ماز_يديتور_ينيت_حالة_فروم_ليفيل": "jaxued.environments.maze.env_editor.MazeEditor.init_state_from_level",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_يديتور_وبسيرفاتيون": "jaxued.environments.maze.env_editor.Observation",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_يديتور_وبسيرفاتيون_ريبلاك": "jaxued.environments.maze.env_editor.Observation.replace",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_يديتور_ينف_بارامس": "jaxued.environments.maze.env_editor.EnvParams",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_يديتور_ينف_بارامس_ريبلاك": "jaxued.environments.maze.env_editor.EnvParams.replace",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_يديتور_ينف_حالة": "jaxued.environments.maze.env_editor.EnvState",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_يديتور_ينف_حالة_ريبلاك": "jaxued.environments.maze.env_editor.EnvState.replace",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_ينف_بارامس": "jaxued.environments.maze.env.EnvParams",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_ينف_بارامس_ريبلاك": "jaxued.environments.maze.env.EnvParams.replace",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_ينف_حالة": "jaxued.environments.maze.env.EnvState",
    "جاكسويد_ينفيرونمينتس_ماز_ينف_ينف_حالة_ريبلاك": "jaxued.environments.maze.env.EnvState.replace",
    "جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_ليفيل": "jaxued.environments.underspecified_env.Level",
    "جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_ليفيل_ريبلاك": "jaxued.environments.underspecified_env.Level.replace",
    "جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_وبسيرفاتيون": "jaxued.environments.underspecified_env.Observation",
    "جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_وبسيرفاتيون_ريبلاك": "jaxued.environments.underspecified_env.Observation.replace",
    "جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_ونديرسبيسيفيد_ينف": "jaxued.environments.underspecified_env.UnderspecifiedEnv",
    "جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_ونديرسبيسيفيد_ينف_اكتيون_سباك": "jaxued.environments.underspecified_env.UnderspecifiedEnv.action_space",
    "جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_ونديرسبيسيفيد_ينف_ريسيت_إلى_ليفيل": "jaxued.environments.underspecified_env.UnderspecifiedEnv.reset_to_level",
    "جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_ونديرسبيسيفيد_ينف_ريسيت_ينف_إلى_ليفيل": "jaxued.environments.underspecified_env.UnderspecifiedEnv.reset_env_to_level",
    "جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_ونديرسبيسيفيد_ينف_ستيب": "jaxued.environments.underspecified_env.UnderspecifiedEnv.step",
    "جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_ونديرسبيسيفيد_ينف_ستيب_ينف": "jaxued.environments.underspecified_env.UnderspecifiedEnv.step_env",
    "جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_ينف_بارامس": "jaxued.environments.underspecified_env.EnvParams",
    "جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_ينف_بارامس_ريبلاك": "jaxued.environments.underspecified_env.EnvParams.replace",
    "جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_ينف_حالة": "jaxued.environments.underspecified_env.EnvState",
    "جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_ينف_حالة_ريبلاك": "jaxued.environments.underspecified_env.EnvState.replace",
}

JAXUED_CONSTS = {
}

IMPORT_MODULES = ['jaxued', 'jaxued.environments.maze.env', 'jaxued.environments.maze.env_editor', 'jaxued.environments.maze.env_solved', 'jaxued.environments.maze.level', 'jaxued.environments.maze.renderer', 'jaxued.environments.maze.util', 'jaxued.environments.underspecified_env', 'jaxued.level_sampler', 'jaxued.linen', 'jaxued.utils', 'jaxued.wrappers.autoreplay', 'jaxued.wrappers.autoreset']
IMPORT_CHECK = r"(?<![\w.])(?:jaxued)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JAXUED_HELP = [
    "# jaxued - مكتبة jaxued للغة APL",
]

_JAXUED_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jaxued_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JAXUED_CONSTS:
        return JAXUED_CONSTS[word]
    if word in JAXUED_FUNCS:
        return JAXUED_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JAXUED_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JAXUED_TOKEN.sub(_jaxued_replace, text)
