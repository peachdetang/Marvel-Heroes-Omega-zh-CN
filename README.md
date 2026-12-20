# Marvel Heroes Omega 1.52 简体中文补丁

**v0.1 预览版 · Windows 64 位 · 客户端 1.52.0.1700**

给《漫威英雄 Omega》添加简体中文界面、任务与技能文本、过场字幕，并补齐两套界面字体缺少的简体字。非官方社区项目，免费分享。需要自行准备游戏客户端，本补丁不提供游戏或服务器。

> **测试范围**　已在原版文件副本上验证安装、字体生成和卸载。生成的字体与开发时安装的文件逐字节一致。已检查字形轮廓，尚未在游戏中逐页验证显示效果，欢迎反馈。

## 安装

1. 先正常启动一次游戏，让它生成用户配置。退出游戏和启动器。确认游戏根目录下有 `Data` 和 `UnrealEngine3` 两个文件夹。
2. 在 GitHub 点 **Code → Download ZIP**，把外层压缩包解压到游戏目录以外的文件夹。保留里面的 `zh-CN.zip` 原样，不用再解压。
3. 安装 [Python 3.12 64 位](https://www.python.org/downloads/windows/)，保留 Python Launcher。打开含有 `install.py` 的文件夹，在资源管理器地址栏输入 `powershell` 并回车。
4. 依次运行以下两行。第一行联网安装压缩库，第二行离线安装补丁。把引号里的路径改成自己的游戏根目录。

```powershell
py -3.12 -m pip install --only-binary=:all: lzokay==2.1.0
py -3.12 install.py "D:\SteamLibrary\steamapps\common\Marvel Heroes"
```

看到“安装成功”后，用平时的启动方式进入游戏。用 Tahiti 的玩家照常启动即可。检查任务追踪、英雄技能和物品提示中的“任务”“专属”“伤害”等字。

安装器只修改四个文本分包、中文语言描述、两份中文本地化文件、界面字体和两份用户配置。保留英文资源。原有文件备份在游戏根目录的 `MHO-ZH-backup-v01`，请保留该目录，勿上传个人备份。

## 仍是英文或出现方框

- **还是英文**　退出后检查 Windows 文档目录下的 `My Games\Marvel Heroes\MarvelGame\Config`。在 `MarvelEngine.ini` 里确认 `Language=CHI`，在 `MarvelGame.ini` 里确认 `LocaleDirectory=chi.all`。有过启动后语言变回 `INT` 的情况。若游戏提供 Language 菜单，可选择 Chinese 后重启。同时确认启动器指向同一份游戏。
- **找不到配置**　可在安装命令后追加 `--config "实际的Config文件夹路径"`，卸载时也使用相同参数。
- **字体版本不匹配**　安装器会在写入前停止。不支持其他版本或已经修改过的字体。请先用自己的原版备份恢复，切勿强行跳过校验。
- **出现方框**　界面字体与动画字幕字体分开加载。补丁处理界面字体，部分字幕、玩家名、聊天生僻字或特效文字仍可能缺字。反馈时请附客户端版本、出问题的界面、缺字前后文字和打码截图。请勿提交账号、密码、完整日志或游戏文件。
- **仍有英文或用词奇怪**　上游作者估算消息字符串翻译约 85%。繁简转换按字典处理，部分术语可能保留台版用词。商城、动画内嵌文字和服务端成就可能仍显示英文。未包含服务端成就修改。上游还报告过中文模式下任务奖励图标残留。

## 卸载与重新安装

退出游戏，在补丁文件夹中运行下列命令，路径与安装时一致。

```powershell
py -3.12 install.py "D:\SteamLibrary\steamapps\common\Marvel Heroes" --restore
```

该命令恢复安装前的文件，并移除本次新增的语言文件。**两份 INI 会恢复到安装前的状态**，若之后改过画质、按键等设置，先另存当前配置。卸载后保留备份目录。确认游戏正常后，将该目录移到别处再安装新版。若文件在安装后被其他补丁更改，卸载会停止，请先比对备份。

## 字体处理与校验

内置 Noto Sans TC 的 Bold 和 Medium 对简体文本分别缺少 865 个字。计入字幕文本后，每套补入 867 个字形。为维持原有字形数量和资源长度，复用了两版文本均未使用的部分字位。安装器用玩家本机的原版资源重建字体，仓库不包含完整 UPK、客户端程序或个人配置。请勿把语言数据包直接覆盖到游戏目录。

| MarvelFonts_SF.upk | SHA-256 |
|---|---|
| 支持的原版 | `43b7f8576a487601e812607e1c18f3ced659629de22b0cf7c7ae97b601adf76e` |
| v0.1 生成结果 | `11a8be30b998e8d7487afd729de6f88caefe3676c5a87aa27b184f5d0ca8efca` |

## 来源与致谢

- 基于 [wcc2car 制作的繁体中文补丁](https://github.com/wcc2car/mho_1.52_Traditional-Chinese-localization-patch) 2026-08-25 版转换，感谢原作者允许免费分享。参见[作者发布帖](https://forum.gamer.com.tw/C.php?bsn=19765&snA=3438)。
- 简化采用 [OpenCC](https://github.com/BYVoid/OpenCC) 的 TSCharacters 和 TSPhrases 词典，保留文本分包的字节偏移。许可见 OpenCC-LICENSE.txt。
- 新增轮廓取自 [Noto Sans SC](https://github.com/google/fonts/tree/main/ofl/notosanssc)，转换为游戏所需的轮廓记录，按 SIL OFL 1.1 提供，见 OFL.txt。语言包内两份 JSON 按目标字体命名，仅包含替换表和新增字形。
- 使用 [lzokay](https://pypi.org/project/lzokay/) 读写压缩数据。游戏、角色与商标归各自权利人所有。本项目与官方无隶属关系。
