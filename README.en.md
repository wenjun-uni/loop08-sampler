# LOOP / 08 · Browser sampler

![LOOP 08](showcase/cover.svg)

[简体中文](README.md) · [Architecture & roadmap · 中文](DEVELOPMENT.md) · [Checks](https://github.com/wenjun-uni/loop08-sampler/actions/workflows/checks.yml) · **[Try it online](https://wenjun-uni-projects.wenjunzeng.chatgpt.site/demo/loop08-sampler/)** · [Releases](https://github.com/wenjun-uni/loop08-sampler/releases)

Load your own short clips into eight pads, arrange a 16-step grid and export one loop as WAV. The sampler starts empty and runs in the browser.

![LOOP 08 · Sample session](showcase/preview.png)

## Try a recording

Extract the project and open `index.html` in recent desktop Chrome or Edge. No account or installation is required.

1. Click an empty pad and import a short recording you own. WAV is a useful first test. A waveform should appear.
2. Click the pad again to audition it. The keyboard shortcuts are **A S D F** and **Z X C V**.
3. Enable a step, then press Space to start or pause. In overdub mode, taps align to the nearest step.
4. Adjust the tempo and select **WAV** to export. Press Esc to stop and return to the beginning.

## Media limits

Each file can be up to 25 MB. The sampler takes the first six seconds and converts audio to 44.1 kHz mono. Video files need a browser-decodable audio track. Video is previewed locally and excluded from WAV output.

Switching tabs pauses the loop. Refreshing or closing the page clears clips and edits. Export your work first.

## Related projects

[SOMEDAY](https://github.com/wenjun-uni/someday-winter-post) · [Bilingual Caption Player](https://github.com/wenjun-uni/bilingual-caption-player) · [All projects](https://github.com/wenjun-uni/wenjun-uni)

## License

[MIT](LICENSE) applies to the original code contributed here. Upstream code, third-party data, assets and trademarks retain their own terms.
