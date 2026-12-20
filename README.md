# Marvel Heroes Omega 1.52 简体中文补丁

**v0.2 直接覆盖版** · Windows 64 位 · 适用客户端 1.52.0.1700

## [下载简体中文覆盖包（约 26 MB）](https://github.com/peachdetang/Marvel-Heroes-Omega-zh-CN/releases/download/v0.2/MHO-1.52-zh-CN-v0.2.zip)

在 Releases 里选择 **MHO-1.52-zh-CN-v0.2.zip**。GitHub 自动生成的 Source code 和 Code → Download ZIP 不含完整覆盖包。

无需 Python，无需运行脚本。包含简体界面、任务、技能文本、过场字幕和补齐简体字形的界面字体。v0.2 调整了安装方式，文本和字形与 v0.1 相同。已装 v0.1 且显示正常的玩家无需重装，请保留原备份。

## 安装

1. 先运行一次游戏，再退出游戏和启动器。找到同时包含 Data 和 UnrealEngine3 的游戏根目录。
2. 把下面列出的已有文件和文件夹备份到游戏目录以外，记下哪些原本不存在。覆盖版不自动备份。
~~~
UnrealEngine3\MarvelGame\CookedPCConsole\MarvelFonts_SF.upk
UnrealEngine3\MarvelGame\Localization\CHI
Data\Game\Loco\chi.all
Data\Game\Loco\chi.all.locale
~~~
3. 解压下载的 ZIP。将里面的 **Data** 和 **UnrealEngine3** 一起复制到游戏根目录，合并文件夹并替换同名文件。不要删除整个原目录。安装后应能找到 Data\Game\Loco\chi.all 下的四个 .string 文件。
4. 正常启动游戏。若仍显示英文，在可用的 Language 菜单选择 Chinese 后重启。若没有该选项或设置未保存，请按下一节操作。

## 手动切换中文

退出游戏，打开 Windows 文档目录下的 **My Games\Marvel Heroes\MarvelGame\Config**，备份以下两个文件后修改已有行，保存并重新启动。

| 文件 | 设置 |
|---|---|
| MarvelEngine.ini | Language=CHI |
| MarvelEngine.ini | bSubtitlesEnabled=True（游戏引擎段） |
| MarvelGame.ini | LocaleDirectory=chi.all |

若设置又变回 INT，请核对启动器实际使用的客户端目录和当前 Windows 用户的文档目录。

## 还原与兼容性

退出游戏，将备份复制回原位置。只移除安装前不存在的补丁文件，保留其他游戏资源。如果改过 INI，请恢复之前的设置。不要和其他字体补丁混用。原版 MarvelFonts_SF.upk 的 SHA-256 应为：

~~~text
43B7F8576A487601E812607E1C18F3CED659629DE22B0CF7C7AE97B601ADF76E
~~~

## 已知限制

- 两套界面字体各补入 867 个字形，复用了补丁文本未使用的字位。部分聊天生僻字、昵称或使用独立字体的字幕仍可能显示方框。
- 上游作者估算消息字符串约 85% 已翻译。繁简转换可能保留台版术语，商城、特效和服务器成就可能仍显示英文。未修改服务器。中文模式有任务奖励图标残留的反馈。
- 已核对压缩包和字体轮廓，尚未逐页实机验证。反馈请附客户端版本、界面位置和隐去个人信息的截图。请勿上传账号、完整日志或备份文件。
- 本项目是非官方社区补丁，需要自行准备匹配的游戏客户端。仓库里原有的 install.py 和 zh-CN.zip 仅供旧版使用，直接覆盖版无需使用这两个文件。

## 来源与致谢

- 基于 [wcc2car 制作的繁体中文补丁](https://github.com/wcc2car/mho_1.52_Traditional-Chinese-localization-patch) 2026-08-25 版转换，感谢原作者允许免费分享。参见[作者发布帖](https://forum.gamer.com.tw/C.php?bsn=19765&snA=3438)。
- 简化采用 [OpenCC](https://github.com/BYVoid/OpenCC) 的 TSCharacters 和 TSPhrases 词典，保留文本分包的字节偏移。许可见 OpenCC-LICENSE.txt。
- 新增轮廓取自 [Noto Sans SC](https://github.com/google/fonts/tree/main/ofl/notosanssc)，转换为游戏所需的轮廓记录，按 SIL OFL 1.1 提供，见 OFL.txt。
- 游戏与商标归各自权利人所有。

覆盖包 SHA-256
~~~text
73c27890b69036c647f991125e4a190c01816272efd95490d8fbc650c124d3b8
~~~
