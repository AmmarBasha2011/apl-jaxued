Last updated: 2026-12-11

# مكتبة jaxued للغة APL

مكتبة jaxued للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jaxued`.

## التثبيت

```
عمار مكتبة تحميل jaxued
```

أو من داخل مشروعك:

```apl
استورد jaxued
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jaxued`، فلازم تكون متسطبة:

```
pip install jaxued
```

## الكلمات اللي بتضيفها

**105 عنصراً عربياً** (الدوال: 105، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جاكسويد_ليفيل_سامبلير_سامبلير` | `jaxued.level_sampler.Sampler` | دالة |
| `جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير` | `jaxued.level_sampler.LevelSampler` | دالة |
| `جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_أدرج` | `jaxued.level_sampler.LevelSampler.insert` | دالة |
| `جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_أدرج_باتش` | `jaxued.level_sampler.LevelSampler.insert_batch` | دالة |
| `جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_جد` | `jaxued.level_sampler.LevelSampler.find` | دالة |
| `جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_جلب_ليفيلس` | `jaxued.level_sampler.LevelSampler.get_levels` | دالة |
| `جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_جلب_ليفيلس_يكسترا` | `jaxued.level_sampler.LevelSampler.get_levels_extra` | دالة |
| `جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_حدّث` | `jaxued.level_sampler.LevelSampler.update` | دالة |
| `جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_حدّث_باتش` | `jaxued.level_sampler.LevelSampler.update_batch` | دالة |
| `جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_ستالينيس_ويغتس` | `jaxued.level_sampler.LevelSampler.staleness_weights` | دالة |
| `جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_سكور_ويغتس` | `jaxued.level_sampler.LevelSampler.score_weights` | دالة |
| `جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_عينة_ريبلي_ديسيسيون` | `jaxued.level_sampler.LevelSampler.sample_replay_decision` | دالة |
| `جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_عينة_ريبلي_ليفيل` | `jaxued.level_sampler.LevelSampler.sample_replay_level` | دالة |
| `جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_عينة_ريبلي_ليفيلس` | `jaxued.level_sampler.LevelSampler.sample_replay_levels` | دالة |
| `جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_فريشنيس_ويغتس` | `jaxued.level_sampler.LevelSampler.freshness_weights` | دالة |
| `جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_فلوش` | `jaxued.level_sampler.LevelSampler.flush` | دالة |
| `جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_ليفيل_ويغتس` | `jaxued.level_sampler.LevelSampler.level_weights` | دالة |
| `جاكسويد_ليفيل_سامبلير_ليفيل_سامبلير_ينيتياليز` | `jaxued.level_sampler.LevelSampler.initialize` | دالة |
| `جاكسويد_لينين_ريسيت_RNN` | `jaxued.linen.ResetRNN` | دالة |
| `جاكسويد_وتيلس_أقصى_مك` | `jaxued.utils.max_mc` | دالة |
| `جاكسويد_وتيلس_بوسيتيف_قيمة_لوس` | `jaxued.utils.positive_value_loss` | دالة |
| `جاكسويد_وتيلس_راكم_رولاوت_إحصاءات` | `jaxued.utils.accumulate_rollout_stats` | دالة |
| `جاكسويد_وتيلس_كومبوت_أقصى_ريتورنس` | `jaxued.utils.compute_max_returns` | دالة |
| `جاكسويد_وتيلس_كومبوت_أقصى_متوسط_ريتورنس_يبكاونت` | `jaxued.utils.compute_max_mean_returns_epcount` | دالة |
| `جاكسويد_ورابيرس_اوتوريبلي_اوتو_ريبلي_حالة` | `jaxued.wrappers.autoreplay.AutoReplayState` | دالة |
| `جاكسويد_ورابيرس_اوتوريبلي_اوتو_ريبلي_حالة_ريبلاك` | `jaxued.wrappers.autoreplay.AutoReplayState.replace` | دالة |
| `جاكسويد_ورابيرس_اوتوريبلي_اوتو_ريبلي_غلاف` | `jaxued.wrappers.autoreplay.AutoReplayWrapper` | دالة |
| `جاكسويد_ورابيرس_اوتوريبلي_اوتو_ريبلي_غلاف_اكتيون_سباك` | `jaxued.wrappers.autoreplay.AutoReplayWrapper.action_space` | دالة |
| `جاكسويد_ورابيرس_اوتوريبلي_اوتو_ريبلي_غلاف_ريسيت_ينف_إلى_ليفيل` | `jaxued.wrappers.autoreplay.AutoReplayWrapper.reset_env_to_level` | دالة |
| `جاكسويد_ورابيرس_اوتوريبلي_اوتو_ريبلي_غلاف_ستيب_ينف` | `jaxued.wrappers.autoreplay.AutoReplayWrapper.step_env` | دالة |
| `جاكسويد_ورابيرس_اوتوريسيت_اوتو_ريسيت_حالة` | `jaxued.wrappers.autoreset.AutoResetState` | دالة |
| `جاكسويد_ورابيرس_اوتوريسيت_اوتو_ريسيت_حالة_ريبلاك` | `jaxued.wrappers.autoreset.AutoResetState.replace` | دالة |
| `جاكسويد_ورابيرس_اوتوريسيت_اوتو_ريسيت_غلاف` | `jaxued.wrappers.autoreset.AutoResetWrapper` | دالة |
| `جاكسويد_ورابيرس_اوتوريسيت_اوتو_ريسيت_غلاف_اكتيون_سباك` | `jaxued.wrappers.autoreset.AutoResetWrapper.action_space` | دالة |
| `جاكسويد_ورابيرس_اوتوريسيت_اوتو_ريسيت_غلاف_ريسيت_ينف_إلى_ليفيل` | `jaxued.wrappers.autoreset.AutoResetWrapper.reset_env_to_level` | دالة |
| `جاكسويد_ورابيرس_اوتوريسيت_اوتو_ريسيت_غلاف_ستيب_ينف` | `jaxued.wrappers.autoreset.AutoResetWrapper.step_env` | دالة |
| `جاكسويد_ورابيرس_اوتوريسيت_اوتو_ريسيت_فينيت_حالة` | `jaxued.wrappers.autoreset.AutoResetFiniteState` | دالة |
| `جاكسويد_ورابيرس_اوتوريسيت_اوتو_ريسيت_فينيت_حالة_ريبلاك` | `jaxued.wrappers.autoreset.AutoResetFiniteState.replace` | دالة |
| `جاكسويد_ورابيرس_اوتوريسيت_اوتو_ريسيت_فينيت_غلاف` | `jaxued.wrappers.autoreset.AutoResetFiniteWrapper` | دالة |
| `جاكسويد_ورابيرس_اوتوريسيت_اوتو_ريسيت_فينيت_غلاف_اكتيون_سباك` | `jaxued.wrappers.autoreset.AutoResetFiniteWrapper.action_space` | دالة |
| `جاكسويد_ورابيرس_اوتوريسيت_اوتو_ريسيت_فينيت_غلاف_ريسيت_ينف_إلى_ليفيل` | `jaxued.wrappers.autoreset.AutoResetFiniteWrapper.reset_env_to_level` | دالة |
| `جاكسويد_ورابيرس_اوتوريسيت_اوتو_ريسيت_فينيت_غلاف_ستيب_ينف` | `jaxued.wrappers.autoreset.AutoResetFiniteWrapper.step_env` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_رينديرير_ماز_رينديرير` | `jaxued.environments.maze.renderer.MazeRenderer` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_رينديرير_ماز_رينديرير_ريندير_حالة` | `jaxued.environments.maze.renderer.MazeRenderer.render_state` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_رينديرير_ماز_رينديرير_ريندير_ليفيل` | `jaxued.environments.maze.renderer.MazeRenderer.render_level` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ليفيل_ليفيل` | `jaxued.environments.maze.level.Level` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ليفيل_ليفيل_إلى_نص` | `jaxued.environments.maze.level.Level.to_str` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ليفيل_ليفيل_حشو_إلى_شاب` | `jaxued.environments.maze.level.Level.pad_to_shape` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ليفيل_ليفيل_حمّل_بريفابس` | `jaxued.environments.maze.level.Level.load_prefabs` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ليفيل_ليفيل_ريبلاك` | `jaxued.environments.maze.level.Level.replace` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ليفيل_ليفيل_ستاك` | `jaxued.environments.maze.level.Level.stack` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ليفيل_ليفيل_فروم_نص` | `jaxued.environments.maze.level.Level.from_str` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ليفيل_ليفيل_هل_ويل_فورماتيد` | `jaxued.environments.maze.level.Level.is_well_formatted` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_وتيل_ماك_ليفيل_جينيراتور` | `jaxued.environments.maze.util.make_level_generator` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_وتيل_ماك_ليفيل_موتاتور` | `jaxued.environments.maze.util.make_level_mutator` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_وتيل_ماك_ليفيل_موتاتور_مينيماكس` | `jaxued.environments.maze.util.make_level_mutator_minimax` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_اكتيونس` | `jaxued.environments.maze.env.Actions` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_سولفيد_ماز_سولفيد` | `jaxued.environments.maze.env_solved.MazeSolved` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_سولفيد_ماز_سولفيد_أدنى_ستيبس_إلى_جول` | `jaxued.environments.maze.env_solved.MazeSolved.min_steps_to_goal` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_سولفيد_ماز_سولفيد_هل_سولفيبل` | `jaxued.environments.maze.env_solved.MazeSolved.is_solveable` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_سولفيد_ماز_سولفيد_وبتيمال_قيمة` | `jaxued.environments.maze.env_solved.MazeSolved.optimal_value` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_سولفيد_ماز_سولفيد_ينيت_حالة_فروم_ليفيل` | `jaxued.environments.maze.env_solved.MazeSolved.init_state_from_level` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_سولفيد_ينف_حالة` | `jaxued.environments.maze.env_solved.EnvState` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_سولفيد_ينف_حالة_ريبلاك` | `jaxued.environments.maze.env_solved.EnvState.replace` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_ماز` | `jaxued.environments.maze.env.Maze` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_ماز_اكتيون_سباك` | `jaxued.environments.maze.env.Maze.action_space` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_ماز_جلب_وبس` | `jaxued.environments.maze.env.Maze.get_obs` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_ماز_ريسيت_ينف_إلى_ليفيل` | `jaxued.environments.maze.env.Maze.reset_env_to_level` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_ماز_ستيب_ينف` | `jaxued.environments.maze.env.Maze.step_env` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_ماز_هل_تيرمينال` | `jaxued.environments.maze.env.Maze.is_terminal` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_ماز_ينيت_حالة_فروم_ليفيل` | `jaxued.environments.maze.env.Maze.init_state_from_level` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_ماك_ماز_طبّق` | `jaxued.environments.maze.env.make_maze_map` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_وبسيرفاتيون` | `jaxued.environments.maze.env.Observation` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_وبسيرفاتيون_ريبلاك` | `jaxued.environments.maze.env.Observation.replace` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_يديتور_ماز_يديتور` | `jaxued.environments.maze.env_editor.MazeEditor` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_يديتور_ماز_يديتور_اكتيون_سباك` | `jaxued.environments.maze.env_editor.MazeEditor.action_space` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_يديتور_ماز_يديتور_جلب_وبس` | `jaxued.environments.maze.env_editor.MazeEditor.get_obs` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_يديتور_ماز_يديتور_ريسيت_ينف_إلى_ليفيل` | `jaxued.environments.maze.env_editor.MazeEditor.reset_env_to_level` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_يديتور_ماز_يديتور_ستيب_ينف` | `jaxued.environments.maze.env_editor.MazeEditor.step_env` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_يديتور_ماز_يديتور_هل_تيرمينال` | `jaxued.environments.maze.env_editor.MazeEditor.is_terminal` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_يديتور_ماز_يديتور_ينيت_حالة_فروم_ليفيل` | `jaxued.environments.maze.env_editor.MazeEditor.init_state_from_level` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_يديتور_وبسيرفاتيون` | `jaxued.environments.maze.env_editor.Observation` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_يديتور_وبسيرفاتيون_ريبلاك` | `jaxued.environments.maze.env_editor.Observation.replace` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_يديتور_ينف_بارامس` | `jaxued.environments.maze.env_editor.EnvParams` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_يديتور_ينف_بارامس_ريبلاك` | `jaxued.environments.maze.env_editor.EnvParams.replace` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_يديتور_ينف_حالة` | `jaxued.environments.maze.env_editor.EnvState` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_يديتور_ينف_حالة_ريبلاك` | `jaxued.environments.maze.env_editor.EnvState.replace` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_ينف_بارامس` | `jaxued.environments.maze.env.EnvParams` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_ينف_بارامس_ريبلاك` | `jaxued.environments.maze.env.EnvParams.replace` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_ينف_حالة` | `jaxued.environments.maze.env.EnvState` | دالة |
| `جاكسويد_ينفيرونمينتس_ماز_ينف_ينف_حالة_ريبلاك` | `jaxued.environments.maze.env.EnvState.replace` | دالة |
| `جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_ليفيل` | `jaxued.environments.underspecified_env.Level` | دالة |
| `جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_ليفيل_ريبلاك` | `jaxued.environments.underspecified_env.Level.replace` | دالة |
| `جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_وبسيرفاتيون` | `jaxued.environments.underspecified_env.Observation` | دالة |
| `جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_وبسيرفاتيون_ريبلاك` | `jaxued.environments.underspecified_env.Observation.replace` | دالة |
| `جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_ونديرسبيسيفيد_ينف` | `jaxued.environments.underspecified_env.UnderspecifiedEnv` | دالة |
| `جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_ونديرسبيسيفيد_ينف_اكتيون_سباك` | `jaxued.environments.underspecified_env.UnderspecifiedEnv.action_space` | دالة |
| `جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_ونديرسبيسيفيد_ينف_ريسيت_إلى_ليفيل` | `jaxued.environments.underspecified_env.UnderspecifiedEnv.reset_to_level` | دالة |
| `جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_ونديرسبيسيفيد_ينف_ريسيت_ينف_إلى_ليفيل` | `jaxued.environments.underspecified_env.UnderspecifiedEnv.reset_env_to_level` | دالة |
| `جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_ونديرسبيسيفيد_ينف_ستيب` | `jaxued.environments.underspecified_env.UnderspecifiedEnv.step` | دالة |
| `جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_ونديرسبيسيفيد_ينف_ستيب_ينف` | `jaxued.environments.underspecified_env.UnderspecifiedEnv.step_env` | دالة |
| `جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_ينف_بارامس` | `jaxued.environments.underspecified_env.EnvParams` | دالة |
| `جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_ينف_بارامس_ريبلاك` | `jaxued.environments.underspecified_env.EnvParams.replace` | دالة |
| `جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_ينف_حالة` | `jaxued.environments.underspecified_env.EnvState` | دالة |
| `جاكسويد_ينفيرونمينتس_ونديرسبيسيفيد_ينف_ينف_حالة_ريبلاك` | `jaxued.environments.underspecified_env.EnvState.replace` | دالة |
