from __future__ import annotations

import json
import time
from dataclasses import asdict, dataclass

import gradio as gr


@dataclass
class MockModelState:
    model_id: str
    loaded_at_unix: float


DEFAULT_EXAMPLES = [
    "Me llamo Wolfgang y vivo en Berlin",
    "Los ingredientes de una tortilla de patatas son: huevos, patatas y cebolla",
]


def load_model(model_id: str) -> tuple[MockModelState | None, str]:
    model_id = (model_id or "").strip() or "Helsinki-NLP/opus-mt-es-ca"
    state = MockModelState(model_id=model_id, loaded_at_unix=time.time())
    return state, f"已加载（模拟）：{model_id}（未下载权重）"


def translate(state: MockModelState | None, text: str) -> tuple[str, str]:
    text = (text or "").strip()
    if not text:
        return "", ""

    meta = {
        "status": "mock",
        "note": "本界面仅用于流程与可视化展示，不会自动下载或执行真实推理。",
        "model": asdict(state) if state else None,
        "source_language": "es",
        "target_language": "ca",
        "pipeline": "Seq2Seq / Marian (conceptual)",
    }

    # 纯占位：用可逆规则模拟“翻译结果”
    mock_out = "[ca:mock] " + text[::-1]
    return mock_out, json.dumps(meta, ensure_ascii=False, indent=2)


with gr.Blocks(title="opus-mt-es-ca WebUI（可视化演示）") as demo:
    gr.Markdown(
        """
# opus-mt-es-ca WebUI（可视化演示）

本项目提供一个**轻量级 Web 界面**，用于展示西班牙语→加泰罗尼亚语的机器翻译模型在工程化落地时的典型交互流程。

注意：为满足“快速复现实验界面”的模板化需求，本页面默认采用**模拟加载与模拟推理**，不触发大文件下载。
"""
    )

    with gr.Row():
        model_id = gr.Textbox(
            label="模型标识（仅用于展示）",
            value="Helsinki-NLP/opus-mt-es-ca",
            interactive=True,
        )
        load_btn = gr.Button("加载模型（模拟）", variant="primary")

    model_state = gr.State(value=None)
    load_status = gr.Textbox(label="加载状态", interactive=False)

    gr.Markdown("""---
## 翻译测试（界面可视化）
""")

    with gr.Row():
        inp = gr.Textbox(
            label="输入（西班牙语）",
            lines=4,
            placeholder="在此输入西班牙语句子……",
            value=DEFAULT_EXAMPLES[0],
        )
        out = gr.Textbox(label="输出（加泰罗尼亚语，模拟）", lines=4, interactive=False)

    translate_btn = gr.Button("开始翻译（模拟）")

    meta = gr.Code(label="推理元信息（模拟）", language="json")

    gr.Examples(
        examples=[[s] for s in DEFAULT_EXAMPLES],
        inputs=[inp],
        label="示例输入",
    )

    load_btn.click(load_model, inputs=[model_id], outputs=[model_state, load_status])
    translate_btn.click(translate, inputs=[model_state, inp], outputs=[out, meta])


if __name__ == "__main__":
    demo.queue()
    demo.launch(server_name="127.0.0.1", server_port=7860)
