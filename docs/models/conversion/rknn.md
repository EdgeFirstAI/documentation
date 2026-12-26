# Rockchip RKNN Converter

The **Rockchip RKNN Converter** compiles an ONNX model exported from an EdgeFirst Studio training session into a Rockchip `.rknn` model for the NPU in the Rockchip RK3588 and RK3588S processors. The model is built with Rockchip's RKNN-Toolkit2 2.5.0 and runs on the RK3588 through Rockchip's `librknnrt` runtime.

The converter offers **INT8**, **INT16** and **FP16** precision. The quantized precisions are calibrated on the training session's calibration snapshot. FP16 keeps the accuracy of the float model and needs no calibration.

The Rockchip RKNN Converter applies [Smart Quantization](/models/conversion/#smart-quantization) by cutting the detection head at the boundaries the trainer's [`split_hints`](/models/metadata/#split-hints) declare. The cut is made per stride (feature-map scale), and the **Output Splitting** option chooses where the box decoding runs: on the CPU (**Smart**) or on the NPU (**Logical**). Both options produce separate outputs per stride, which avoids a single 8,400-anchor output tensor that the RK3588 cannot represent.

## Studio Launch Form

| Field | Values | Default | Meaning |
|-------|--------|---------|---------|
| Target Device (`target`) | Rockchip RK3588 / RK3588S (`rk3588`) | `rk3588` | Target Rockchip processor. |
| Precision (`precision`) | INT8 / INT16 / FP16 | INT8 | Numeric format of the weights and activations. |
| Output Splitting (`split_mode`) | Smart / Logical | Smart | Where the box decoding runs; see below. |
| Calibration Algorithm (`algorithm`) | Normal / MMSE / KL divergence | Normal | How activation ranges are calibrated for INT8 and INT16. Ignored for FP16. |
| Calibration Samples (`max_samples`) | 0–500 (`0` = all) | `100` | Samples taken from the calibration snapshot. Ignored for FP16. |

### Precision

| Precision | Use when | Notes |
|-----------|----------|-------|
| **INT8** (default) | You want the fastest model. | 8-bit weights and activations. Needs the calibration snapshot. |
| **FP16** | You want the accuracy of the float model, or no calibration snapshot is available. | Half-precision float. Runs at about half the frame rate of INT8. |
| **INT16** | — | 16-bit weights and activations. The model converts, but it does not run on the current RK3588 runtime (`librknnrt` 2.5.0). The conversion records a warning. |

### Output Splitting

- **Smart** (default) splits the detection head upstream, per stride, so each scale is quantized on its own. The raw box and score tensors of each stride are separate outputs, and the box decoding runs on the CPU in the EdgeFirst HAL. This gives the best quantized accuracy.
- **Logical** keeps the box decoding on the NPU and produces one output per stride (`output_stride_8`, `output_stride_16` and `output_stride_32` for a 640×640 model). The metadata tells the runtime to join them into the model's single logical output, as described in [Model Metadata](/models/metadata/#merge-strategy).

Choose Smart unless you have a reason to keep the box decoding on the NPU. The conversion never substitutes one option for the other: if the selected split cannot be applied, the conversion fails with a message naming the reason. Both options need the trainer's split hints, so end-to-end exports whose outputs are already-decoded detections cannot be converted. Outputs that the split does not cover, such as segmentation prototypes, are kept unchanged.

### Calibration Algorithm

| Algorithm | Meaning |
|-----------|---------|
| **Normal** (default) | Min/max activation ranges. The fastest option. |
| **MMSE** | Chooses ranges that minimize the mean squared error. Much slower and uses more memory: about 37 minutes against about 20 seconds for Normal on a nano model with 100 samples. |
| **KL divergence** | Chooses ranges that minimize the KL divergence between the float and quantized activations. Slower than Normal, and much faster than MMSE. |

The algorithm is ignored for FP16.

## Supported Models

The converter accepts YOLO detection and segmentation models trained in Studio: YOLOv5, YOLOv8, YOLO11 and YOLO26. End-to-end (NMS-free) exports cannot be converted; use the standard export.

YOLO11 detection has been converted in every precision and with both splitting options. The other families have been converted in FP16. Validation on RK3588 hardware is in progress, and this page will list validated models and results when it is complete.

## What You Get

One self-contained file, named:

```text
{session name}-{t-id}-{precision}-{smart|logical}[-{mmse|kld}].rk3588.rknn
```

for example `my-session-t-1a2b-int8-smart-mmse.rk3588.rknn`. The file is uploaded to the training session. The tags map to the launch form as follows:

| Tag | Setting |
|-----|---------|
| `int8` / `int16` / `fp16` | Precision |
| `smart` / `logical` | Output Splitting |
| `mmse` / `kld` | Calibration Algorithm MMSE / KL divergence (absent for Normal and for FP16) |

The file contains:

- The compiled RKNN model.
- Embedded [EdgeFirst metadata](/models/metadata/) (`edgefirst.json` and `labels.txt`) in a ZIP archive appended to the model.
- A compiled [`outputs[]`](/models/metadata/#output-specification) array describing each physical output, its shape, data type and quantization, so the runtime can decode the boxes, scores and masks.
- An `rknn` section recording the converter version, the settings, the toolchain versions, the input the model takes, the checks run after the build and any warnings.

The conversion also uploads two files to the training session, named after the model with the `.rknn` extension replaced:

- `{same name}.build.log` is the log of the RKNN-Toolkit2 build.
- `{same name}.report.json` is the report of the conversion, with the status, the settings, the checks and the warnings.

### Model input

The input of the model is NHWC, and `input.shape` in the metadata is the shape of the converted model. The compiled model normalizes its input itself, so the application passes camera pixels with no preprocessing.

| Precision | Input | Range |
|-----------|-------|-------|
| INT8, INT16 | 8-bit RGB image (`uint8`) | 0 to 255 |
| FP16 | Half-precision float (`float16`) | 0 to 255 |

## Converting Your Model

Once training completes in EdgeFirst Studio:

{% include-markdown "discrete/models/convert_to_rknn.md" heading-offset=0 %}

## Calibration

INT8 and INT16 conversions need the training session's [calibration snapshot](calibration.md), which Studio passes to the converter automatically. The converter checks the snapshot against the model before quantizing and fails with a clear error if they do not match. FP16 conversions need no snapshot.

## Checking the Result

A conversion fails only when no model is produced. A model that is produced but is not expected to work as it is, such as an INT16 model on the current runtime, or a build whose compiler logged error lines, is still uploaded, with its warnings recorded. When the conversion finishes with warnings, read them in:

- The final message of the **Converting** stage in Studio.
- The `warnings` list of the `rknn` section in the model's `edgefirst.json`.
- The `.report.json` uploaded beside the model. The `.build.log` shows the full toolkit output.

After the build, the converter also runs the converted model in Rockchip's simulator on samples from the calibration snapshot and compares each output with the same model run in float. The comparison is recorded in the report and the metadata; it is not a run on the NPU.

## Notes

- The converter consumes the ONNX export of an EdgeFirst Studio training session; Studio's training pipelines always emit the right format.
- Conversion runs on CPU in the cloud; no Rockchip hardware is involved. A nano model with 100 calibration samples converts in about 20 seconds at INT8 with Normal calibration.
- A build is stopped after 5 hours.

## Known Limitations

- Models built by this converter have not been validated on RK3588 hardware yet; validation is in progress.
- INT16 models do not run on `librknnrt` 2.5.0.
- Logical outputs, and FP16 models with Smart splitting, are decoded by EdgeFirst HAL releases after 0.42.1. Smart INT8 and INT16 models are also decoded by earlier releases.
- With Logical splitting, each stride's output shares one INT8 scale across boxes, scores and, for segmentation models, mask coefficients. For detection models the cost is small. For INT8 segmentation models the mask coefficients widen the range, which makes the boxes and scores less precise; use Smart splitting, INT16 or FP16 for segmentation.
- Models without the trainer's split hints, such as end-to-end exports, cannot be converted.
- A split is refused, with the reason, when the per-stride tensors do not have static shapes that match the model's input size, when the head has operators between the prediction convolutions and the merge that the converter does not handle, or when the model has more than one input. Logical splitting also needs ONNX opset 13 or later and a batch size of 1.
- The `.rknn` bytes of two identical conversions differ slightly, so the file's checksum identifies one build, not the settings that produced it.
- A build that is killed because it ran out of memory fails with a message that says so. MMSE uses the most memory.
