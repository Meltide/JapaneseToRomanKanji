# 日语音频文件名转换器

由于本人抽象MP3不支持显示日语，遂使用DeepSeek Harness跑了这个神秘项目 (x)

作用：把音频文件名中的日文转换为简体汉字+罗马音的组合，使MP3正常显示歌名

默认只预览，不会改动文件；加上 `--apply` 才会真正重命名

## 效果示例

| 原文件名                                                  | 转换后                                                       |
| --------------------------------------------------------- | ------------------------------------------------------------ |
| `マインドブランド.mp3`                                    | `Mind Brand.mp3`                                             |
| `インドア系ならトラックメイカー.mp3`                      | `Indoor系Nara Track Maker.mp3`                               |
| `チルノのパーフェクトさんすう教室 - miko.flac`            | `Cirno No Perfect Sansuu教室 - miko.flac`                    |
| `緋色月下、狂咲ノ絶 (1st Anniversary Remix) - nayuta.wav` | `绯色月下、狂Saki No绝 (1st Anniversary Remix) - nayuta.wav` |
| `魔理沙は大変なものを盗んでいきました - ARM/miko.aac`     | `魔理沙Wa大变Na Mono Wo盗N De Iki Mashita - ARM/miko.aac`    |
| `夜桜街道 - 沙紗飛鳥.mp3`                                 | `夜樱街道 - 沙纱飞鸟.mp3`                                    |

> Windows 文件名不能包含 `/`，实际文件中的斜杠会按 Windows 规则替换为 `_`；表里的斜杠仅用于展示“保留原文”的效果。

## 安装

需要 Python 3.10 或更高版本。

```powershell
python -m pip install -r requirements.txt
```

依赖：

- [janome](https://pypi.org/project/janome/)：日语分词
- [pykakasi](https://pypi.org/project/pykakasi/)：假名转罗马音
- [zhconv](https://pypi.org/project/zhconv/)：汉字简体转换

## 使用

### 图形界面（Tkinter）

不习惯命令行可以直接运行：

```powershell
python gui.py
```

也可以把文件夹作为初始目录：

```powershell
python gui.py "D:\Music\东方"
```

GUI 支持：

- 选择文件夹、递归子文件夹；
- 预览原文件名和新文件名；
- 切换「片假名只转罗马音」模式；
- 自定义输出格式（`{kanji}`、`{roman}`、`{Roman}`、`{original}`）；
- 自定义扩展名和名称覆盖表；
- 确认后批量重命名，自动处理重名冲突；
- 自动写入更改记录，并可从记录恢复原曲名；
- 扫描和重命名在后台线程执行，不会卡住界面。

如果使用构建好的 EXE，双击 `JapaneseAudioRenamerGUI.exe` 即可。

### 命令行

先预览（`--dry-run` 是默认行为）：

```powershell
python rename_audio.py "D:\Music\东方"
```

确认无误后真正改名：

```powershell
python rename_audio.py "D:\Music\东方" --apply
```

递归处理子文件夹：

```powershell
python rename_audio.py "D:\Music\东方" --recursive --apply
```

### 输出格式

用 `--format` 自定义文件名格式，支持：

- `{kanji}`：保留的汉字部分；
- `{roman}`：罗马音，单词之间用空格分隔；
- `{Roman}`：罗马音，用大小写分隔，单词之间不加空格；
- `{original}`：原曲名。

默认格式是 `{kanji}{roman}`：

| 格式 | 示例输出 |
| --- | --- |
| `{kanji}{roman}` | `Cirno No Perfect Sansuu教室 - miko.flac` |
| `{kanji} {roman}` | `Cirno No Perfect Sansuu 教室 - miko.flac` |
| `{kanji}{Roman}` | `CirnoNoPerfectSansuu教室 - miko.flac` |
| `{kanji}{roman} ({original})` | `Cirno No Perfect Sansuu教室 - miko (チルノのパーフェクトさんすう教室 - miko).flac` |

命令行示例：

```powershell
python rename_audio.py "D:\Music\东方" --format "{kanji}{roman} ({original})" --apply
```

GUI 的「输出格式」下拉框内置以下模板，选项文字中会带上示例预览；下拉框右侧有「预览」标签和一个只读预览框，实时显示当前格式对示例文件名的完整效果。也可以直接输入自定义格式：

- `{kanji}{roman}`
- `{kanji} {roman}`
- `{kanji}{Roman}`
- `{kanji}{roman} ({original})`

占位符决定保留哪些部分以及汉字/罗马音之间的分隔方式，不会改变原曲名中的先后顺序。

### 更改记录与还原

使用 `--apply` 时会自动在目标文件夹写入 `rename_history.jsonl`，记录每次重命名的原路径和新路径。也可以指定其他位置：

```powershell
python rename_audio.py "D:\Music\东方" --apply --log "D:\Music\rename_history.jsonl"
```

先预览还原：

```powershell
python rename_audio.py --restore "D:\Music\东方\rename_history.jsonl"
```

确认后执行还原：

```powershell
python rename_audio.py --restore "D:\Music\东方\rename_history.jsonl" --apply
```

还原按记录倒序执行；如果新文件不存在或原文件名已被占用，会跳过该条并给出提示。

GUI 里点击「恢复原曲名...」时，会先检查当前文件夹下是否存在 `rename_history.jsonl`：

- 存在：直接弹出「是否按这个记录恢复原曲名」的确认框，不需要选择文件；
- 不存在：弹出文件选择窗口，手动选择 JSONL 记录。

更改记录里的路径是相对于 `rename_history.jsonl` 所在目录保存的，所以把整个音乐文件夹或 U 盘从 `I:` 换到 `K:` 后仍然可以还原。旧版记录里的绝对路径也会尝试替换盘符和匹配相对后缀来恢复。

### 片假名只转罗马音

默认会把片假名还原为英语/外来语原文。如果不想做这一步，加 `--no-loanwords`（别名 `--katakana-romaji`）：

```powershell
python rename_audio.py "D:\Music\东方" --no-loanwords
```

| 原文件名                                       | 默认模式                                  | `--no-loanwords`                              |
| ---------------------------------------------- | ----------------------------------------- | --------------------------------------------- |
| `マインドブランド.mp3`                         | `Mind Brand.mp3`                          | `Maindo Burando.mp3`                          |
| `インドア系ならトラックメイカー.mp3`           | `Indoor系Nara Track Maker.mp3`            | `Indoa系Nara Torakku Meikaa.mp3`              |
| `チルノのパーフェクトさんすう教室 - miko.flac` | `Cirno No Perfect Sansuu教室 - miko.flac` | `Chiruno No Paafekuto Sansuu教室 - miko.flac` |

这个模式不读取“片假名 → 英语”的译名，所以 `チルノ` 会变成 `Chiruno` 而不是 `Cirno`；片假名复合词仍会按词边界加空格，例如 `トラックメイカー` → `Torakku Meikaa`

只处理指定扩展名：

```powershell
python rename_audio.py "D:\Music" --extensions mp3,flac,wav --apply
```

使用额外的名称覆盖表：

```powershell
python rename_audio.py "D:\Music" --overrides my_names.json --apply
```

`my_names.json` 的格式：

```json
{
    "チルノ": "Cirno",
    "レミリア": "Remilia"
}
```

其他选项：

```text
--format FORMAT                     输出格式，默认 {kanji}{roman}
--log PATH                          指定更改记录文件
--restore LOG                       按记录反向还原（默认预览，配合 --apply 执行）
--no-loanwords, --katakana-romaji   片假名只转罗马音，不还原为英语/外来语
--quiet, -q                          只输出汇总
--version                            显示版本
```

## 转换规则

1. **分词**：用 Janome 对日文部分分词；纯平假名再用内置词表做一次动态规划分词，避免把 `さんすう` 拆成 `さんす` + `う`
2. **片假名**：默认查内置的外来语词表，还原为原文，例如 `マインド` → `mind`、`ブランド` → `brand`、`トラックメイカー` → `track maker`。词表由 JMdict 的片假名/外来语条目生成；查不到时退回罗马音。加 `--no-loanwords` 可跳过这一步，全部按罗马音输出
3. **汉字**：用 zhconv 和日文新字体映射转成简体，并检查结果是否属于 **GB2312** 字符集；例如 `緋` → `绯`、`絶` → `绝`、`桜` → `樱`、`変` → `变`。如果某个汉字没有 GB2312 简体形式（例如 `咲`），则按日语读音转罗马音，例如 `咲` → `Saki`
4. **平假名**：转罗马音；助词 `は` / `へ` / `を` 分别读作 `Wa` / `E` / `Wo`
5. **大小写**：每个罗马音/英文单词首字母大写
6. **空格**：
    - 罗马音之间用空格分隔：`No Perfect Sansuu`
    - 罗马音与汉字之间不分隔：`Sansuu教室`、`魔理沙Wa`
    - 原有的 ASCII 文本、空格、括号、连字符等保持不变：` - miko`、` (1st Anniversary Remix)`

## 自定义

- `data/name_overrides.json`：片假名词语/专名的固定译法。示例里 `チルノ` → `Cirno` 就来自这里，也可以用它修正个别外来语。
  - 已收录常见东方人名及其变种：全名（`レミリア・スカーレット` → `Remilia Scarlet`）、短名（`レミィ`、`フラン`、`パチュ`、`ミスティ`、`メディ`、`ナズ`）、平假名写法（`ちるの`、`れみりあ`、`ふらん`、`ぱちゅ`、`うどんげ`）。
  - 也收录了常见 VOCALOID/UTAU 歌姬名，例如 `ミク` → `Miku`、`リン` → `Rin`、`レン` → `Ren`、`ルカ` → `Luka`、`MEIKO`、`KAITO`、`GUMI`、`テト`、`ユカリ`、`マキ`、`ウナ`、`あかり` 等。
  - 名字后面接 `ちゃん` 等后缀时会分开输出，例如 `チルノちゃん` → `Cirno Chan`；`--no-loanwords` 模式下仍会保持名字的完整分词，但输出罗马音，例如 `ちるの` → `Chiruno`。
- `data/variant_map.json`：额外的异体字 → 简体字映射，例如 `髙` → `高`
- `data/shinjitai_map.json`：日文新字体 → GB2312 简体字映射，例如 `桜` → `樱`、`変` → `变`
- `data/kokuji.json`：需要转罗马音的日文国字/异体字列表及读音
- `data/katakana_english.json`：片假名 → 外来语原文词表
- `data/hiragana_words.json`：平假名分词词表

这些数据文件已经随程序提供，通常不需要改动。`data/shinjitai_map.json` 可用 `python tools/build_shinjitai_map.py` 重新生成；其余词典数据的生成方法见 `tools/build_data.py` 顶部说明。原始 JMdict / KANJIDIC2 数据不随程序分发

## 自动构建 Windows EXE

仓库已配置 GitHub Actions：[build-exe.yml](.github/workflows/build-exe.yml)。每次 `git push`（任意分支）都会在 `windows-latest` 上自动：

1. 安装 `requirements.txt` 和 PyInstaller；
2. 运行完整测试；
3. 用 [JapaneseAudioRenamer.spec](JapaneseAudioRenamer.spec) 构建两个单文件 EXE：
   - `JapaneseAudioRenamer.exe`：命令行版；
   - `JapaneseAudioRenamerGUI.exe`：Tkinter 图形界面版；
4. 分别对两个 EXE 做冒烟测试；
5. 把两个 EXE 作为构建产物上传，保留 30 天；
6. 如果推送的是 `v*` tag，自动创建 GitHub Release，并附上两个 EXE 和自动生成的 Release Notes。

在 GitHub 仓库的 **Actions → Build Windows EXE → 对应运行 → Artifacts** 下载 `JapaneseAudioRenamer-windows-x64` 即可。artifact 内含两个 EXE 和发布用 zip，都已内置 `data/` 和三个 Python 依赖，目标机器不需要安装 Python。

### 发布 Release

推送一个 `v` 开头的 tag 即可自动发布：

```powershell
git tag v1.0.0
git push origin v1.0.0
```

工作流会完成测试和构建后，在 **Releases** 页面创建 `v1.0.0`，上传：

- `JapaneseAudioRenamer-windows-x64.zip`：包含两个 EXE、README 和 LICENSE；
- `JapaneseAudioRenamer.exe`：命令行版；
- `JapaneseAudioRenamerGUI.exe`：图形界面版；
- `LICENSE`。

带连字符的 tag（例如 `v1.0.0-beta.1`）会自动标记为 prerelease，Release 标题为 `JapaneseToRomanKanji v1.0.0`。也可以手动运行工作流，在 `release_tag` 输入框填入要发布的 tag。

> 普通分支 push 只构建并上传 Actions artifact，不会创建 Release；只有 `v*` tag 或手动指定 `release_tag` 时才发布。

Release 使用 `GITHUB_TOKEN` 发布，工作流已声明 `contents: write`。如果发布步骤返回 403，请到仓库 **Settings → Actions → General → Workflow permissions** 确认允许读写权限，或把默认权限设为 **Read and write permissions**。

本地构建：

```powershell
python -m pip install -r requirements.txt "pyinstaller==6.22.3"
python -m PyInstaller --noconfirm --clean JapaneseAudioRenamer.spec
.\dist\JapaneseAudioRenamer.exe --help
.\dist\JapaneseAudioRenamerGUI.exe
```

## 测试

```powershell
python -m unittest discover -s tests -v
```

测试覆盖了上面的示例，以及 GB2312 汉字检查、日文新字体映射、国字读音、平假名分词、助词、片假名复合词、VOCALOID 名称、`--no-loanwords` 模式、输出格式模板、更改记录还原、半角片假名、文件名安全处理和 GUI 预览逻辑

## 已知限制

- 片假名外来语的“原文”依赖词表；词表没有的专名会退回罗马音，可用 `--overrides` 补充
- 日语汉字有多音读法；没有 GB2312 简体形式而需要转罗马音时，程序使用分词器给出的读音或 pykakasi 的默认读音，个别名字可能读错
- 只改文件名，不改音频标签（ID3 / Vorbis Comment 等）
- 更改记录默认保存相对于 JSONL 文件所在目录的路径，因此整个文件夹/U 盘换盘符后仍可还原；旧版绝对路径记录会尝试按当前盘符和路径后缀自动重定位
- 程序以 Windows 文件名规则做安全处理：`<>:"/\|?*` 会替换为 `_`，保留名（`CON` 等）会加前缀
- 默认不递归；需要处理子文件夹时加 `--recursive`
