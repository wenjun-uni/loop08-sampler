# LOOP / 08

![LOOP 08](showcase/cover.svg)

[English](README.en.md) · [架构、开发与路线图](DEVELOPMENT.md) · [自动测试](https://github.com/wenjun-uni/loop08-sampler/actions/workflows/checks.yml) · **[在线演示](https://wenjun-uni-projects.wenjunzeng.chatgpt.site/demo/loop08-sampler/)** · [发布版本](https://github.com/wenjun-uni/loop08-sampler/releases)

一台在浏览器里运行的八键音视频采样器。把自己录制的声音或带音轨的短视频放上采样垫，用 16 步网格编排、叠录，再导出一个循环。两个原始版本共用同一套界面和采样逻辑，公开版从空白采样垫开始。

![LOOP 08 · 示例画面](showcase/preview.png)

## 直接运行

在电脑上下载并解压仓库，用近期版本的 Chrome 或 Edge 打开 `index.html`。不需要安装依赖，也不需要账号。

1. 点击任意空垫导入一个本地短片段。WAV 文件兼容性较好，视频需要浏览器能解码其中的音轨。
2. 点按同一个垫试听，或按 **A S D F / Z X C V** 选择相应采样。使用「换样」替换当前垫。
3. 点亮下方的节拍格，再按空格播放或暂停。开启「叠录」后，敲击会对齐到最近的格子。
4. 调节 BPM，满意后点 WAV 保存一个循环。按 Esc 停止并回到开头。

## 文件与隐私

每份素材最多 25 MB，使用开头 6 秒，音频转换成 44.1 kHz 单声道。视频只用于本机预览，WAV 导出不含视频。文件和网格存在当前页面的内存中，刷新或关闭即清空。请仅导入有权使用的素材。

## 手动验收

用自录的一次轻敲声试验。导入后应出现波形，点亮格子后可听到循环。导出 WAV 再打开，确认能播放。切换到其他标签时，循环会自动暂停。

## 相关项目

[SOMEDAY](https://github.com/wenjun-uni/someday-winter-post) · [Bilingual Caption Player](https://github.com/wenjun-uni/bilingual-caption-player) · [作品目录](https://github.com/wenjun-uni/wenjun-uni)

## 许可范围

本项目的原创代码采用 [MIT 许可](LICENSE)。上游代码、第三方数据、素材和商标分别遵循原有条款。
