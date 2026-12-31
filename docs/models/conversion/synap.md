# Synaptics SyNAP Converter

The **Synaptics SyNAP Converter** converts an ONNX detection model exported from an EdgeFirst Studio training session into a SyNAP model (`.synap`) for the NPU in the Synaptics SL1680 processor. It is validated on the Toradex Luna SL1680 board.

The Synaptics SyNAP Converter applies [Smart Quantization](/models/conversion/#smart-quantization) by cutting the graph at the per-scale detection head. The NPU returns the raw box tensor and the raw class logits of each stride, each with its own quantization scale, and the box decoding, sigmoid and NMS run on the CPU in the EdgeFirst HAL decoder. Decoding the boxes on the NPU at 8 bits loses most of the box precision, so every Studio conversion uses the split head.

## Studio Launch Form

| Field | Values | Default | Meaning |
|-------|--------|---------|---------|
| Select Training Session (`training_session`) | a completed training session | | The session whose ONNX model is converted. The converted model is uploaded to the same session. |
| Precision (`precision`) | `uint8` / `uint8-int16head` | `uint8` | How the model is quantized. |

### Precision

| Form option | Value | Quantization |
|-------------|-------|--------------|
| uint8 (fastest) | `uint8` (default) | Every layer is `uint8`. |
| uint8 with an int16 head (most accurate boxes) | `uint8-int16head` | `uint8`, except the first layer of each box and class branch of the head and the layers it feeds, which are `int16`. |

On yolov8n, the int16 head adds 0.003 AP, 2.2 ms of NPU inference and 4.4 ms end to end; see [Measured Results](#measured-results).

## What You Get

A `.synap` file named `<onnx stem>-<precision>.sl1680.synap`, uploaded to the training session. It is a zip archive holding:

- `bundle.json`, `0/model.nb` and `0/model.json`: the compiled SyNAP model.
- `edgefirst.json`: the [EdgeFirst metadata](/models/metadata/) in schema v2, which the HAL decoder reads and the SyNAP runtime ignores.
- `labels.txt`: one class label per line, from the training session's `labels.txt` when it has one, otherwise from the model.

`edgefirst.json` has two logical outputs, `boxes` and `scores`, each with one physical child per stride in ascending stride order. Each child records the SyNAP output tensor name, its NCHW shape, its data type and quantization (`scale`, `zero_point`), and its stride. `boxes` carries `encoding: dfl` for YOLOv8, YOLO11 and YOLOv5, or `encoding: direct` for YOLO26. `scores` carries `activation_required: sigmoid`, since the tensors are raw class logits. The HAL decoder binds the runtime's output tensors to these children by shape, level by level, boxes before scores.

The other top-level fields, such as `decoder_version`, `dataset`, `input`, `model` and `nms`, are copied unchanged from the model's metadata, including `calibration`, the snapshot filename. Only `split_hints` is removed, replaced by the compiled `outputs`. A `synap` section records the toolkit version, the target, the quantization options, the calibration size and the calibration snapshot used.

## Split Head

The converter finds the head from the graph. It walks back from the graph outputs to the nearest convolutions, skips the fixed DFL convolution after the softmax, and groups the rest by stride. The channel count tells the two branches apart: `4 × reg_max` channels for boxes, the class count for scores. Those per-stride convolutions become the model's outputs.

The split supports anchor-free detection heads with per-scale box and class convolutions:

| `decoder_version` | Box encoding |
|-------------------|--------------|
| `yolov8` | DFL, 16 bins |
| `yolo11` | DFL, 16 bins |
| `yolov5` (Studio's anchor-free export) | DFL, 16 bins |
| `yolo26` (one-to-many head, `end2end: false`) | Direct, 4 channels |

## Converting Your Model

Once training completes in EdgeFirst Studio:

{% include-markdown "discrete/models/convert_to_synap.md" heading-offset=0 %}

The converter takes the session's ONNX export: the `.fp32.onnx` file first, then a bare `.onnx`, then `.fp16.onnx`. The task reports its progress on four stages: Download Model, Download Calibration, Converting and Upload Result. A failure is reported on the stage that was running, with the reason.

## Calibration

Calibration is fully automatic. The converter reads the snapshot filename from the `calibration` field of the model's `edgefirst.json` and downloads the Studio snapshot named by it. A snapshot whose description is exactly that filename is used first; failing that, the one snapshot whose description contains it is used, and several such snapshots stop the conversion. From the download, it uses the `.safetensors` file with that filename, or the only `.safetensors` file when there is one.

Before converting, it checks the snapshot against the model input: `uint8` NCHW samples letterboxed to the model's input size, a scale of 1/255 with mean 0 and standard deviation 1, and a content digest that matches the samples. The first 500 samples, in file order, are the calibration set. See [Calibration Snapshot](calibration.md) for the snapshot format.

A model whose `edgefirst.json` has no `calibration` field can't be converted; export it again from its training session.

## Measured Results

COCO val2017 (4,995 images) on a Toradex Luna SL1680, through the EdgeFirst profiler. Times are medians. End to end covers preprocessing on the CPU, NPU inference and decoding.

| Model | Precision | AP | AP50 | NPU inference | End to end |
|-------|-----------|----|------|---------------|------------|
| yolov8n | `uint8` | 0.343 | 0.488 | 18.6 ms | 33.7 ms |
| yolov8n | `uint8-int16head` | 0.346 | 0.490 | 20.8 ms | 38.1 ms |
| yolov5n | `uint8` | 0.323 | 0.471 | 15.1 ms | 30.1 ms |
| yolo11n | `uint8` | 0.354 | 0.504 | 43.8 ms | 58.4 ms |
| yolo26n | `uint8` | 0.356 | 0.524 | 65.6 ms | 79.1 ms |

The FP32 ONNX yolov8n scores 0.367 AP on the same images. AP is averaged over IoU thresholds 0.50 to 0.95; AP50 is at an IoU threshold of 0.50.

## Known Limitations

- Detection models only. Segmentation models, end-to-end heads and unknown decoder versions are refused with an error that names the reason.
- Anchor-based heads, such as the original YOLOv5 head with `encoding: anchor` and objectness scores, are refused. Studio's YOLOv5 export has an anchor-free DFL head and is supported.
- The Studio form always splits the head. It has no option to keep the model's original outputs.
- The model must have one static NCHW input with a batch size of 1.
- A split conversion needs one label per class: a `labels.txt` whose label count differs from the model's class count stops the conversion.
