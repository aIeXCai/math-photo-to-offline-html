# 数学拍题转离线交互课件

这是 `appleona/math-photo-to-geogebra` v1.2.0 的教学场景二创。保留“读题、建约束、验证”的思路，将默认产物从 `.ggb` 改成无外部依赖的单文件 `.html`，方便拷到 U 盘后在教室电脑断网打开。

## WorkBuddy 导入

将本目录打成 ZIP，确保 ZIP 根目录直接包含 `SKILL.md`，再从 WorkBuddy 的“添加技能 → 上传技能”导入。导入后在任务输入框中显式选择 `math-photo-to-offline-html`。

示例提示词：

> 请用 math-photo-to-offline-html 把附件数学题制作成单文件离线 HTML 课件。动点支持拖动和滑块，答案先隐藏。保存到指定目录，并实际用浏览器以 file:// 打开，断网验证两个位置的数值。

`scripts/check_offline_html.py` 检查明显的网络依赖和 HTML 结构；浏览器实测仍是必须步骤。

原仓库：<https://github.com/appleona/math-photo-to-geogebra>。本二创不包含原仓库脚本或参考文件。
