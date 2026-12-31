# Agent Skills

这里收录 8 个 AI Agent 技能，覆盖代码修改、代码审查、昇腾算子开发与测试、推理框架与模型优化、PR 发布。点击技能名可查看完整的触发条件和操作步骤。

## 按任务选择

| 技能 | 适用场景 |
| --- | --- |
| [code-change-protocol](skills/code-change-protocol/SKILL.md) | 开发功能或修复问题时，确认修改范围，设计测试，完成实现、设备验证和复审。 |
| [imreview](skills/imreview/SKILL.md) | 通过 InferMatrixCopilot Direct 审查 PR 或本地改动。 |
| [imreview-v2](skills/imreview-v2/SKILL.md) | 分两轮审查 PR、待提交或待推送的改动，逐条核实问题和修复建议。 |
| [imreview-v3](skills/imreview-v3/SKILL.md) | 两轮审查或复检 PR 和本地改动，检查跨文件契约、测试有效性和修复引入的回归，按需评分。 |
| [ascend-op-review](skills/ascend-op-review/SKILL.md) | 审查 AscendC、Triton-Ascend 等算子的内核、主机端代码、注册和编译产物。 |
| [ascend-op-testing](packages/mindie-sd-operator-skill/skills/ascend-op-testing/SKILL.md) | 仅用于 MindIE-SD 算子开发，验证精度、固定输入稳定性和性能。 |
| [inference-optimization](skills/inference-optimization/SKILL.md) | 定位推理瓶颈，估算优化收益，验证动态 shape、精度与端到端性能，按需配合算子开发和检视。 |
| [pr-publish](skills/pr-publish/SKILL.md) | 整理英文 PR 正文和各版本实验材料，发布后核对远端结果。 |

三个审查版本可以共存。调用时写明技能名，例如 `$imreview-v3 请审查当前分支相对 main 的改动`。使用 InferMatrixCopilot 或 NPU 实测前，请先按对应技能说明准备服务或设备。

## 安装到 Codex

先克隆仓库。在 macOS 或 Linux 上，以下命令均从仓库根目录执行。

```sh
git clone https://github.com/number1roy/agent-skills.git
cd agent-skills
```

### 独立技能

`skills/` 下的 7 个目录可单独安装。以 `imreview-v3` 为例，复制整个目录以保留参考资料和配置。目标已存在时跳过，避免覆盖本地修改。

```sh
skill=imreview-v3
dest="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$dest"
if [ -e "$dest/$skill" ] || [ -L "$dest/$skill" ]; then
  echo "已存在，跳过 $skill"
else
  cp -R "skills/$skill" "$dest/"
fi
```

当前 `imreview-v3` 为 3.1 版，可离线审查。如需对 PR 中的算子改动进行专项检视，请一并安装同级的 `ascend-op-review`。在仓库根目录运行 `python3 -B skills/imreview-v3/evals/run.py` 可执行[离线自测](skills/imreview-v3/evals/evaluation.md)，需 Python 3.9 或更高版本。

### MindIE-SD 专项包

`packages/mindie-sd-operator-skill/` 保留了安装器、版本清单和测试。请使用 Python 3.10 或更高版本运行管理脚本。

```sh
python3 packages/mindie-sd-operator-skill/scripts/manage.py install
python3 packages/mindie-sd-operator-skill/scripts/manage.py verify
```

升级、卸载和自定义安装位置见[专项包说明](packages/mindie-sd-operator-skill/README.md)。安装后重启 Codex 以加载新技能。

## 来源

首次导入自 [vllm-omni-test-result 的 b19ec94 版本](https://github.com/number1roy/vllm-omni-test-result/tree/b19ec949c2a5a942075b0685db0a85dab07e67e2)。本仓库仅收录技能及配套资源，实验结果和 PR 审查记录保留在原仓库。
