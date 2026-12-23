# 答辩 PPT 生成脚本

这个目录用 python-pptx 生成项目根目录下的 `VibeCanvas-项目介绍.pptx`。
不是手工排的，改内容后重新运行即可覆盖。

## 文件分工

| 文件 | 负责什么 |
| --- | --- |
| `theme.py` | 配色、字体、文本框、卡片、表格等基础绘制 |
| `diagrams.py` | 流程图、架构图、代码面板、真实截图框、时间轴 |
| `slides.py` | 27 页的具体文案和版面 |
| `build.py` | 入口，按顺序组装并保存 |
| `assets/home.png` | 第 5 页的真实首屏截图（1600×1000） |
| `evidence/2026-10-30-measurements.md` | 第 16–17 页那些数字的原始记录（环境、命令、结果、未验证项） |

## 重新生成

```powershell
cd C:\Users\Lenovo\Desktop\SaaS\deck
python build.py
```

## 常改的地方

- **改文案**：只动 `slides.py` 里对应页面的字符串，坐标一般不用碰。
- **改配色**：改 `theme.py` 顶部的颜色常量，全局生效。
- **改口号 / 演讲者信息**：`slides.py` 的 `s01_cover` 和 `s18_end`。
- **增减页数**：在 `slides.py` 新增函数，再在 `build.py` 的 `PAGES` 列表里加一行；
  记得同步 `theme.py` 里的 `TOTAL_PAGES`（页脚编号用）。

## 三个提醒

- 页脚写的是 `xx / 27`，由 `TOTAL_PAGES` 控制，改页数时别忘了。
- 每页都写了演讲备注，在 PowerPoint 的「备注」栏能看到；导出 PDF 时不会带上。
- 第 3 章明确标注“非对话还原”，不冒充原始对话；第 26 页附录 A 解释了降级写法。
  如果之后补齐真实案例，替换第 10–15 页与附录 A，不要把“非对话还原”标签留在新内容上。

## 检查排版

生成后可用 PowerPoint 导出 PNG 逐页看：

```powershell
$src = "C:\Users\Lenovo\Desktop\SaaS\VibeCanvas-项目介绍.pptx"
$out = "C:\tmp\vibecanvas_deck_png"
$ppt = New-Object -ComObject PowerPoint.Application
$pres = $ppt.Presentations.Open($src, $false, $false, $false)
$pres.Export($out, "PNG", 1600, 900)
$pres.Close(); $ppt.Quit()
```
