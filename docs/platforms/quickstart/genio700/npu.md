# Running a Model on the NPU

The Genio 700 NPU (MDLA 3.0) runs quantized TensorFlow Lite models. EdgeFirst Yocto for Ezurio gives you two ways to use it: TensorFlow Lite with the Neuron delegate, which runs a `.tflite` model as it is, and MediaTek's NeuroPilot tools, which compile the model ahead of time for the NPU.

The examples use the quantized MobileNetV2 model that the image includes, `/usr/share/benchmark_dla/mobilenet_v2_1.0_224_quant.tflite`. Replace it with your own fully quantized (`int8` or `uint8`) `.tflite` model.

## TensorFlow Lite with the Neuron delegate

`benchmark_model` measures a model's inference time. The settings file selects the Neuron delegate:

```shell
benchmark_model \
    --graph=/usr/share/benchmark_dla/mobilenet_v2_1.0_224_quant.tflite \
    --stable_delegate_settings_file=/usr/share/label_image/stable_delegate_settings.json \
    --num_runs=50
```

Leave out `--stable_delegate_settings_file` to run the same model on the CPU and compare.

## NeuroPilot

`ncc-tflite` compiles a `.tflite` model into a `.dla` file for the NPU, and `neuronrt` runs it:

```shell
ncc-tflite --arch=mdla3.0 \
    /usr/share/benchmark_dla/mobilenet_v2_1.0_224_quant.tflite -o /tmp/mobilenet_v2.dla
head -c 150528 /dev/zero > /tmp/input.bin
neuronrt -m hw -a /tmp/mobilenet_v2.dla -i /tmp/input.bin -o /tmp/output.bin -c 100 -b 100
```

The input file holds one input tensor; 150528 bytes is the 224 × 224 × 3 image that MobileNetV2 takes. `-c 100` runs the model 100 times and reports the total inference time. `neuronrt` needs `-o` for the output tensor.

A model with operators that the NPU does not support can still run through the Neuron delegate, which leaves those operators on the CPU.
