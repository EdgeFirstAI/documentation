# Changelog

All notable changes to the EdgeFirst Studio Documentation are recorded in this
file. The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

- **MediaTek Genio 700 quick start** (`platforms/quickstart/genio700/`): installing EdgeFirst Yocto for Ezurio on the Tungsten700 SMARC from the rescue system with `fw_update`, updates from `latest.json`, and running models on the MDLA through the Neuron delegate or `neuronrt`.
- **3D Annotations section** (`3D/annotations/`): replaces `3D/annotation.md` with an index, 2D annotations, 3D annotations, Objects and Annotation Cases (several annotations per object, replace on draw, Join, and the manual workflow when SAM fails) and Keyboard Hotkeys pages. Clustering (a 3D box from the point cloud) and key frame interpolation are shared includes, and the 2D and 3D AGTG tutorials have new videos (DE-3163).
- **Keyboard Hotkeys reference** (`discrete/datasets/hot_keys.md`): the 3D and 2D canvases, editing, sequences, the SAM2 sidebar and audit mode, included by the 3D annotations hotkeys page and the Studio gallery page (DE-3163, DE-2832).
- **Import MCAPs tutorial** (`datasets/tutorials/import.md`, `discrete/datasets/import_mcaps.md`): importing an MCAP recording with the MCAP Importer app (DE-2204).
- **Studio sign-up and login pages and a Maivin annotate page** (`platforms/quickstart/{maivin,raivin}/studio.md`, `platforms/quickstart/maivin/annotate.md`) (DE-3163).
- **AGTG App and AutoSAM** (`studio/agtg.md`, `studio/apps.md`): an AGTG App section with a screenshot explaining that the app runs a server dedicated to hosting SAM2 for the annotation process, an AutoSAM introduction (the AGTG-App dependency that auto-annotates and formulates 3D boxes, built on a fork of SAM2), and AGTG Apps with the EdgeFirst Studio SAM 2 Server app on the Apps page (DE-3163).

### Changed

- **Studio gallery page revamped** (`studio/datasets/gallery.md`): the gallery header controls, filters, Actions menu, editor toolbar and ribbon, and the AI Segment Tool (AGTG) sidebar and ribbon buttons, with links to the AGTG algorithm and tutorials (DE-2832).
- **Annotations page** (`studio/datasets/annotations.md`): links to the gallery editor reference and to Objects and Annotation Cases for how annotations tie to unique objects.
- **Supported file formats listed for image and video import** (`discrete/datasets/import_{images,videos}.md`), with refreshed image importer screenshots (DE-2204).
- **Importer Apps list** (`studio/apps.md`): MCAP Upload and Platform Recording Upload are separate entries (DE-2204).
- **Maivin and Raivin quick starts reordered** (`platforms/quickstart/{maivin,raivin}/`): project creation comes before device setup, the Raivin steps include the Web UI, and the index step lists and navigation match (DE-3163).
- **3D MLOps pages** (`3D/index.md`, `3D/viewers.md`, `datasets/tutorials/annotations/{automatic,manual}.md`): a more inviting introduction, the depth map and 3D boxes numbering in the viewers page, the manual tutorial split into 2D and 3D headings, and the automatic tutorial slimmed down to share its common content.
- **Fusion training** (`models/training/fusion.md`, `discrete/models/train_fusion.md`): Fusion-specific "New Session" button and settings screenshots.
- **EdgeFirst Studio links follow the docs version**: pages write `instance.edgefirst.studio`, which the build replaces with `test.edgefirst.studio`, `stage.edgefirst.studio` or `edgefirst.studio` for the branch being published, so `test`, `stage`, `saas` and `main` hold identical content. Literal hosts are kept for pages about a specific instance and for production-only content such as public datasets. A strict build fails on hyperlinks to `test.edgefirst.studio` or `stage.edgefirst.studio`.
- **Branch workflow** (`CONTRIBUTING.md`): pull requests target `test`, and a `promote` workflow opens the `test` → `stage` → `saas` → `main` promotion pull requests, each leaving the target identical to the source. A branch guard on pull requests rejects history from `stage`, `saas` or `main` entering `test` and promotions out of order.
- Spellcheck dictionary (`assets/known_words.txt`): new 3D annotation, gallery and import terms.

### [2026-11-13-rc]

#### Added

- **Semantic segmentation model metadata** (`models/metadata.md`): an `input.preprocessing` block for normalization (the `unsigned`, `signed`, `raw` and `imagenet` presets or per-channel mean and std on 0–255 values), resize mode, reference interpolation, and letterbox placement, pad value and pad space; the `semantic` decoder with its `upsample`, `decode_mode`, `threshold` and `background_index` fields, per-pixel scores and in-graph argmax class maps, the accurate and fast decode modes with their letterbox geometry and pixel-center nearest sampling, and the `int64` dtype; reserved `class_logits` and `mask_logits` outputs with the `num_queries` dimension and the `no_object_index` and `mask_activation` fields for mask-classification models; and a SegFormer B1 example. Additive to schema version 2 (EDGEAI-2329).
- **Clock Synchronization and Timestamps page** (`perception/clock_sync.md`): the three timestamps carried by every middleware message (`header.stamp`, the Zenoh sample timestamp, and MCAP `publish_time`/`log_time`), the Linux clocks behind them, and the acquisition-time contract for source publishers, derived publishers, the Recorder, the dataset Publisher and Replay, including how a clock step inside a recording is marked with `clock_step` and `clock_sync` metadata and handled as a segment boundary.  Documents the Maivin time sources (no persistent RTC, chrony with GNSS PPS and NTP, optional PTP for sensors), the boot sequence, resilience to late or absent synchronization, a per-topic service reference, a recording inspection script and troubleshooting (DE-2964).
- **Profiling the Middleware** (`perception/profiling.md`): the Tracy-based workflow for the perception services, covering which services are instrumented and what each one reports, the required Tracy version and the prebuilt downloads for Windows, Linux, and macOS, enabling `TRACY` in `/etc/default/<service>`, connecting through the profiler's network discovery, headless capture with `tracy-capture`, reading the timeline and finding the expensive stage through the Statistics and Find zone views, and the limits of the current tooling (EDGEAI-1667).
- **Message Schemas section** (`perception/index.md`): the [EdgeFirst Schemas](https://github.com/EdgeFirstAI/schemas) repository, the borrow-based CDR decoding which reads fields at recorded offsets rather than materializing them, and measured decode times for the largest variant of each schema the services publish against Fast-CDR and Cyclone DDS.
- **`lidar/imu` topic** (`perception/topics/{index,lidar}.md`): the inertial readings reported by the LiDAR sensor itself, which fields are populated, and its use by the ground plane filter.
- **Torizon for Maivin 2026.08.0 release notes** (`platforms/software/release_notes.md`): new section above 2025.01 covering Torizon OS 7.7.0, the meta-edgefirst middleware, hostname topic namespaces, the EdgeFirst Schemas 4.0 wire format, the Model Zoo default model, camera modes, Web UI 4.4, the resolved EDGEAI issues, the per-package version table, and upgrade notes.
- **Known Issues for 2026.08.0** (`platforms/software/issues.md`): the customer-visible errata from the release page with EDGEAI keys and workarounds, plus the "No update available" deployment-origin repair.
- **OSTree channels and upgrade flow** (`platforms/software/updates.md`): release, testing, and develop channels, `ostree admin upgrade` with no arguments, switching channels with `switch`, repairing the origin with `set-origin`, rollback, version string and `/etc/os-release` fields, and static deltas.
- **Hostname Namespaces and Topic Overview** (`perception/topics/index.md`): the Zenoh session namespace convention replacing the `rt/` prefix and a table of every stock topic with its schema and service.
- **Upload from the Web UI** (`perception/data_collection/publishing.md`): Studio login from the top ribbon and the Basic and Extended (AGTG) upload modes of the MCAP dialog; on-device export with `publisher zip`.
- **Camera Frame developer example** (`perception/dev/examples/camera.md`): `CameraFrame` and `Tensor` based zero-copy frame access replacing the `DmaBuffer` example; `CameraFrame`, `Tensor`, `TensorPlane`, and `TensorStamped` added to the EdgeFirst Messages API reference, with `edgefirst-schemas` pinned to the 4.x series in `requirements.txt` so the generated reference matches the documented wire format.
- Sensor Network section (`platforms/networking/networking.md`): `ethernet1-radar` and `ethernet1-lidar` NetworkManager profiles, policy routing, the automotive Ethernet master service, and the PTP grandmaster and GNSS disciplined chrony time stack.
- **EdgeFirst Dataset Format 2026.10** (`datasets/format/schema.md`): the `ignore` and `exclude` annotation flags with their labeled and unlabeled semantics, JSON representation, sources, and the EdgeFirst Studio upload behavior; the `truncation` and `occlusion` attribute columns with their VisDrone and KITTI scales and the JSON `attributes` object; and an IMU orientation section defining `pose` as `[roll, pitch, yaw]` in signed degrees following ROS REP-103 (DE-2971).
- **Migration from 2026.04 to 2026.10** (`datasets/format/migration.md`): the changes, `edgefirst-client migrate` for 2026.04 files, reading 2026.04 files without migrating, and a table of the `pose` and `location` array orders written by each EdgeFirst Client and EdgeFirst Publisher release before 2026.10 with Polars code to bring older files in line (DE-2971).
- **Offline COCO datasets and VisDrone import** (`client/import.md`): converting an extracted COCO directory with `coco-to-arrow --images --link` into one Arrow or Parquet dataset with inferred splits, the `visdrone-to-arrow` converter and its `--keep-ignored` option, and the annotations EdgeFirst Studio does not store yet (DE-2971).
- **CLI reference commands for edgefirst-client 2.15.0** (`client/cli/reference.md`): the `version` dataset-versioning group, `delete-samples`, `visdrone-to-arrow`, `trainer-schemas`, `trainer-schema`, `start-training-session`, `update-training-session`, `delete-training-sessions`, `update-validation-session`, `delete-validation-sessions`, `validator-schemas`, and the `EDGEFIRST_UPLOAD_BATCHES` and `MAX_TASKS` environment variables.
- **Tiling deployment contract** (`models/metadata.md`, `models/conversion/calibration.md`): tiled and whole-frame modes fixed at export, the evendist v1 grid, per-tile NMS and cross-tile merge settings, required fields and ranges, the training and export records that let a runtime wire a tile-trained model, the tiling sampler version 3.1 in the training examples, and `.keras` and `.pt` weights artifacts with embedded metadata. Calibration snapshots are specified at each exported model's geometry, with grid-tile snapshots counted in tiles under `max_dynamic_range_tiled_v1`, the whole-frame snapshot size warning, the calibration resize modes, and the geometry check converters run before calibrating (DE-2951).
- **`nms_multi_label` metadata key** (`models/metadata.md`) (EDGEAI-2001).
- **Trainer app launch forms** (`models/ultralytics/index.md`, `models/modelpack/index.md`, `models/training/vision.md`): the Ultralytics and ModelPack trainers launch as Studio apps. Documents the Ultralytics Weights source, Input Tiling, export Deployment (tiled or whole-frame, including 1920x1088 and 3840x2176), Frames per Batch and the epoch-level tiling mix, and ModelPack's camera adaptor, letterbox, Input Tiling (SAHI) and tiled validation (DE-2951).
- **Qualcomm Converter page** (`models/conversion/qualcomm.md`): the launch form, optimization profiles and Advanced settings, with guidance on choosing a profile from the IQ-9075 benchmark of eight precision, split and quantization combinations. Added to the conversion index and navigation (DE-3018).
- **PHYTEC phyFLEX-i.MX 95 Libra quick start** (`platforms/quickstart/phytec_imx95/`): setup, capture, import, annotation, training, Neutron conversion, validation and deployment, with PHYTEC added to the platform vendors on the Platforms page (DE-2979).
- **Browser Support Matrix and Pricing Tiers** (`studio/index.md`, `studio/navigation.md`): supported and unsupported browsers, and the pricing tiers (DE-1630).
- **Annotate Dataset step in the Raivin quick start** (`platforms/quickstart/raivin/annotate.md`): checking the restored annotations, adding missing ones with the AGTG tool and fixing boxes by hand, between Restore and Split (EDGEAI-1376).
- **Torizon for Maivin 2026.10.0 release notes and known issues** (`platforms/software/{release_notes,issues}.md`): the 1080p30 default and the Replay service known issue (EDGEAI-2392).

#### Changed

- **Letterbox placement spelled `topleft`** (`models/metadata.md`): `input.preprocessing.letterbox.placement` takes `center` or `topleft`. HAL 0.36.0 wrote `top_left`, which the HAL no longer reads, so models carrying it must be updated (EDGEAI-2360).
- **Class label rules** (`models/metadata.md`): class labels are written with no leading or trailing spaces and no empty names. The HAL trims the names it reads, ignores a label source it cannot use with a warning, and reports names that repeat ignoring case (EDGEAI-2360).
- **Perception section reorganized** (`docs/.nav.yml`): the section now follows the reading flow of the product.  The introduction and the Launcher are followed by Topics and Dataset Collection, renamed from "Dataset Collection Middleware", then a new Advanced group holding 4K Video, Profiling the Middleware and Clock Synchronization and Timestamps, then the Developer Guide and API Reference, with Deep View RT last.  No pages were added or removed.
- **Middleware architecture diagram replaced** (`perception/index.md`, `perception/topics/index.md`): the previous Mermaid diagram routed every service through a single `zenoh` node, which reads as a message broker.  The services are Zenoh peers which discover one another through multicast scouting, so both pages now carry a diagram which groups the services by which side of the session they touch, names the topics each publishes and subscribes, and shows the `zenohd` router as the gateway used to reach the topics from another machine along with the Web UI, on-device, remote, and ROS 2 bridge consumers.  Light and dark variants are supplied through the `#only-light` and `#only-dark` convention.
- **Tracy content on the 4K page** (`perception/4k/index.md`): the monitoring section pointed at Tracy 0.12.2, two releases behind the version the services now require, and duplicated the connection walkthrough.  It now describes what the tiling paths report and links to `perception/profiling.md` for the workflow and the version requirement, keeping the profiler screenshots for the 4K context.  The `TRACY` row of the configuration reference (`platforms/configuration/index.md`) links there as well.
- **Configuration section rewritten for the 2026.08 services** (`platforms/configuration/*.md`): service inventory with short unit names under `maivin.target`, `EnvironmentFile` syntax and empty-value semantics, `/usr/etc/default` defaults, and every key of `/etc/default/{camera,model,recorder,radarpub,lidarpub,fusion}` from the shipped `.default` files including `CAMERA_MODE`, 4K tiling, camera calibration and transforms, `DELEGATE`, `TRACK_SCORE`, `CLASSES`, the unified `model/output` topic and legacy topic opt-in, recorder all-topics default and `CUBE_FPS`, radar transforms and Raivin ultra-short defaults, fusion late-fusion inputs, outputs, EdgeFirst Fusion Model, tracking and bins, and LiDAR sensor type, clustering, ground filter, Ouster and Robosense settings.
- **Topic pages updated to the 2026.08 services** (`perception/topics/*.md`): `camera/frame` replaces `camera/dma`, `model/output` with the `Model` message replaces `boxes2d`/`mask`/`mask_compressed`, fusion `fusion/radar`, `fusion/lidar`, `fusion/boxes3d`, `fusion/occupancy`, and `fusion/model_output` with the `vision_class`/`instance_id`/`track_id` fields, radar and LiDAR `tf_static` transforms and Robosense support, IMU and GPS service details, and all `rt/` prefixes removed.
- **Perception overview** (`perception/index.md`, `perception/launcher.md`): service and library inventory, H.264 (not H.265) encoding, namespace communication model, `--delegate` for the model service, H.264 on by default.
- **Maivin and Raivin quick starts** (`platforms/quickstart/{maivin,raivin}/*.md`, `discrete/platforms/*.md`): Torizon OS 7 architecture, the Camera, Radar, LiDAR, IMU, and GPS landing cards, Camera page overlays, the Radar page Source, Colour, and Elevation controls, the Studio and theme buttons on the top ribbon, and the Camera page replacing the Segmentation View in the setup and deployment walkthroughs (`discrete/models/deploy_on_*.md`, `platforms/software/model_uploads.md`).
- **Hardware pages** (`platforms/hardware/{radar,lidar}.md`): CAN via `can0.service`, NetworkManager sensor profiles instead of `systemd-networkd` files, Robosense E1R support, and PTP time synchronization.
- **Wi-Fi AP** (`platforms/networking/networking.md`): `hostapd` with the `hostapd-network` companion service and `dnsmasq` DHCP replacing the `systemd-networkd` `hostapd.network` configuration.
- **Recording and Replay** (`perception/data_collection/{recording,replay}.md`): all-topics discovery, embedded schemas, publisher timestamps, hostname-stripped channel names, default storage location, Upload action, single-file delete, replay configuration keys, and the 2026.08 replay verification warning.
- **4K pages** (`perception/4k/*.md`): `CAMERA_MODE="4k"` requirement, bare tile topic names, `H264_TILES_TOPICS` now settable from the environment, dropped frame telemetry, `/api/rt/` WebSocket endpoints, publisher prefix detection and stitching memory caveat.
- **Developer guide and examples** (`perception/dev/index.md`, `perception/dev/examples/*.md`): `**` topic discovery showing hostname prefixed keys, opening the session with the hostname namespace, bare topic names in every snippet, legacy topic warnings on the model and SSD examples.
- `edgefirst-client -V` example output updated to the shipped 2.13.2 client; `webui.service` renamed `websrv.service` in the SSH walkthrough.
- **Wi-Fi AP setup corrected** (`platforms/networking/networking.md`): the Maivin does not ship with an access point configured, the section now covers writing `/etc/hostapd.conf` first with example network name and password placeholders, the 32 character SSID and 8 to 63 character WPA-PSK passphrase limits, and the `country_code` regulatory domain, before enabling `hostapd` and `hostapd-network`.
- **Foxglove detection and segmentation walkthroughs** (`perception/data_collection/foxglove.md`, `perception/assets/Raivin_Foxglove_Layout.json`): the image annotations of the bundled Raivin layout and the viewing instructions now use `/model/output` instead of `rt/detect/boxes2d`, `/model/boxes2d`, and `/model/mask_compressed`; the radar cube section states that the cube depends on cube streaming rather than on the recorder defaults.
- **Camera frame example assembles every plane** (`perception/dev/examples/camera.md`): the Python and Rust snippets map the whole DMA buffer from its start and copy each `TensorPlane` by its own `offset` and `used` length, the previous snippets passed the luma plane alone as a complete NV12 frame.
- **Legacy topic warnings on the combined examples** (`perception/dev/examples/{model,lidar,radar}.md`): the combined examples subscribe to `model/boxes2d` and `model/mask`, which are disabled by default, and now point at the `DETECT_TOPIC` and `MASK_TOPIC` settings.
- `fusion/mask_output/tracked` corrected to `fusion/model_output/tracked` in the fusion example (`perception/dev/examples/fusion.md`), and the `pidfd_open` and `pidfd_getfd` arguments corrected in the `camera/frame` sequence diagram (`perception/topics/camera.md`).
- **Dataset Format pages updated to 2026.10** (`datasets/format/{index,schema,conversion,formats,structure}.md`): the current schema version, the deprecated `iscrowd` column as a mirror of `ignore`, version detection using the `ignore` and `exclude` columns, the file-level metadata table marking `box2d_format`, `box2d_normalized`, `box3d_format`, `box3d_normalized`, and `mask_interpretation` as reserved keys that the client does not write or read, the JSON `sensors.gps` fields corrected to `{lat, lon}`, conversion examples for the new flags, attributes, `pose`, and `location`, the Parquet writer settings, the single annotation file rule, and unpadded `{sequence_name}_{frame}` frame names (DE-2971).
- **Instance mask tiles** (`datasets/format/{schema,conversion,migration}.md`): instance segmentation masks may be a tile of the image positioned by a PNG `oFFs` chunk, a clarification of 2026.10 read by EdgeFirst Client 2.17.0 and later, with the reader rules and Python code to place a tile on the image (EDGEAI-2204).
- **Box Formats** (`datasets/format/box_format.md`): `box2d` is always `cxcywh` in Arrow and Parquet and `ltwh` in JSON, and the box format metadata keys are documented as reserved (DE-2971).
- **Migration Guide covers 2025.10 and 2026.04** (`datasets/format/migration.md`): `edgefirst-client migrate` converts 2025.10 files directly to 2026.10, the version detection rules are ordered, and the EdgeFirst Client version table replaces the planned-release note and SDK 3.0 references (DE-2971).
- **Client import and CLI reference for 2.15.0** (`client/import.md`, `client/cli/reference.md`): Parquet accepted wherever an annotation file is read, `generate-arrow` writing the 2026.10 schema, `coco-to-arrow` directory input and image staging, crowd annotations skipped by `import-coco` and `upload-dataset`, the `pose` and `location` order `upload-dataset` reads and the correction older files need, `migrate` to 2026.10, the `version` command renamed `server-version`, token file paths, `download-annotations` types, the upload batch size, and `validate-snapshot` options; the `label_index` type is corrected to `UInt64` (DE-2971).
- `edgefirst-client version` replaced with `edgefirst-client server-version` (`client/index.md`, `client/cli/index.md`, `discrete/models/download_model.md`, `discrete/models/download_fusion_model.md`).
- Spellcheck dictionary (`assets/known_words.txt`): words from the 2.15.0 CLI reference and the `edgefirst_client` Python API reference.
- **Camera mode settings for 2026.10** (`platforms/configuration/camera.md`, `platforms/configuration/mcap_recording.md`, `perception/4k/camera_4k.md`): 1080p30 is the default mode, 1080p60 and 4K30 are the other accepted values, an unknown value falls back to 4K30, a mode change is applied by rebooting, `camera/frame` is recorded as a buffer reference without pixels, and the 4K setup uses `CAMERA_MODE="4K30"` (EDGEAI-2392).
- **RadarExp renamed to EdgeFirst Fusion Model** across the Perception and Platforms pages.
- **Cloud runs hardware table** (`profiler/studio/cloud.md`): lists the model formats each class runs; TFLite runs with XNNPACK on the CPU classes only and the GPU class needs the ONNX export (DE-2973).
- **eIQ Neutron SDK 3.2.3** stated for the profiler i.MX 95 image (`profiler/installation/{docker,imx95}.md`) (EDGEAI-2357).
- **Studio documentation refreshed** (`studio/*.md`, `studio/user/*.md`, `platforms/quickstart/{maivin,raivin}/*.md`): the Studio index, navigation, projects, datasets, snapshots, tasks, models, Apps and account pages and the Maivin and Raivin quick starts updated to the current Studio interface, together with the dataset import, mobile upload, AGTG, model conversion and validation workflow pages and their screenshots (EDGEAI-1376, DE-2979).
- **ModelPack and Ultralytics training pages and benchmarks refreshed** (`models/{modelpack,ultralytics,training}/`) with the current training interface and a new ML steps image (DE-2951).
- **Documentation build locked with uv** (`pyproject.toml`, `uv.lock`, `.github/`): `requirements.txt` replaced by `pyproject.toml` and `uv.lock` on Python 3.12, publishing through `uv sync --locked`, a strict build workflow on every pull request, and weekly Dependabot updates grouped into one pull request.

#### Removed

- **LiDAR depth and reflectivity topics** (`perception/topics/lidar.md`, `perception/topics/index.md`, `perception/dev/examples/lidar.md`): `lidar/depth` and `lidar/reflect` are an obsolete feature and are no longer published by the `lidarpub` service.  Their topic sections, the table rows, the two developer examples, and the `lidar_depth.png` and `lidar_reflect.png` screenshots are removed.
- **Model Mask Compressed example** (`perception/dev/examples/model.md`): the `model/mask_compressed` topic was removed in EdgeFirst Schemas 4.0 and is no longer published, the section documenting it and the `remote` decompression branch of the combined example are removed.
- **Web UI Settings page** (`platforms/configuration/webui.md` and its four screenshots): the `webui` service no longer has a configuration file, the display options moved to the Camera and Radar page controls.  A redirect to `platforms/configuration/index.md` is registered in `mkdocs.yml`.
- **ModelPack tutorials** (`models/modelpack/tutorials/`): the Music Box and Measurement Tape tutorial pages and their assets are removed (DE-2951).
### [2026-08-25-rc]

#### Fixed

- **IMU pose order corrected to `[roll, pitch, yaw]`** (`datasets/format/schema.md`,
  `datasets/format/conversion.md`, `platforms/quickstart/maivin/webui.md`,
  `platforms/quickstart/raivin/webui.md`): the dataset schema `pose` array, the
  Arrow/JSON `sensors.imu` conversion mapping and step table, the "Pose array order"
  tip, the Polars schema comment, and the Maivin/Raivin IMU WebUI descriptions now
  all state `[roll, pitch, yaw]` (previously `[yaw, pitch, roll]` / "pitch, yaw, roll").

### [2026-08-17-rc]

#### Added

- **Validation and Metrics concept page** (`profiler/concepts/validation.md`): new page documenting on-agent validation as it has worked since profiler 1.10.0 — `--validation off|after|during` and its auto-resolution, ground-truth sources, the `metrics.yaml` document structure (COCO summary metrics, per-class rows, `timing.trace`, `timing.concurrency`, `system`, `sahi`), re-scoring with `--predictions`/`--reprocess`/`--trace`, the `report` command, and the `publish` two-step route for memory-constrained segmentation targets.
- **Tiled Inference (SAHI) concept page** (`profiler/concepts/sahi.md`): new page covering `--sahi`, `--sahi-overlap`, `--sahi-convert`, the dashboard `t` toggle, the detection-only constraint, overlap resolution (model metadata with a 10% fallback since 1.16.0), the per-image tile metrics, and the 1.16.1 advisory that earlier tiled runs with skipped frames understated accuracy.
- **Container Images installation page** (`profiler/installation/docker.md`): new page with the GHCR tag matrix (`core`/`onnx`/`tflite`/`imx95`/`imx8mp`/`cuda`), per-target device flags, the `/config` volume, and output-ownership behavior; cross-linked from the Linux, i.MX, and Jetson pages.
- **Cloud Runs page** (`profiler/studio/cloud.md`): new page for the `dispatch` command, the Studio launch form's model picker and Hardware menu, the EC2-named instance classes, dedicated capacity, the default-class throughput caveat, and `platform.yaml` as the canonical machine record.
- All four pages registered in `profiler/.nav.yml`; new profiler-domain terms added to `docs/assets/known_words.txt` (also sorted and de-duplicated).

#### Changed

- **Profiler section updated from its 1.7.0 baseline to profiler 1.16.1** (all pages under `docs/profiler/`): the profiler computes COCO detection and segmentation metrics on-agent and publishes them to Studio — the section's pages and both mermaid diagrams no longer describe a separate cloud validator producing the metrics (`index.md`, `quickstart.md`, `studio/index.md`, `studio/from_studio.md`, `studio/from_profiler.md`).
- **Pipelining page rewritten for the current depth model** (`profiler/concepts/pipelining.md`): five pipeline stages including Materialize Masks, core-aware CPU inference depths (up to 16 via `--inference-depth`), corrected per-backend auto-depth table (Orin Nano pins, RPi5+Hailo 4, CoreML GPU 3), the 1.16.1 preprocess-depth correction, capture-stage bottleneck reporting (`capture_bound`, compute-bottleneck fields), measured worker-concurrency verdicts, `--serialize-core`, and a summary of the TUNING methodology.
- **Quickstart brought to the 1.16.1 command surface** (`profiler/quickstart.md`): all six subcommands, the five-slider launch dialog with the `s` and `t` shortcuts, the Docker install route, console warnings and `-v/-vv/-vvv`, and the clickable/copyable Studio link on completion.
- **Installation pages corrected per target** (`profiler/installation/*.md`): CUDA on Jetson/L4T replaces the stale "ONNX on Jetson is CPU-only" guidance; the removed CoreML compile cache is no longer documented on macOS; delegate tables gain `gpu` and the `qnn` family (with `qnn-dsp` replacing `qnn-cpu`); the Raspberry Pi page documents the sudo elevation flow and `--output-owner`; the Kinara page leads troubleshooting with the elevated-access requirement and adds the per-layer NPU breakdown; stale `--version 1.0.1` install pins removed; TFLite runtime library corrected to `libtensorflow-lite.so` with `TFLITE_LIBRARY_PATH`; Hailo batching documented as under development (runs per-frame today).
- **Studio integration pages corrected** (`profiler/studio/*.md`): the removed `--no-validate` flag replaced with `--validation off`; token-based CI authentication (`--token`/`--url`, `TOKEN`/`URL`) documented; `--training-session` artifact listing behavior corrected; the `publish` command documented; session re-run flag semantics, dataset-cache locking, and re-scoring workflows added.

#### Fixed

- **Host section no longer documents a username field** (`models/metadata.md`):
  the schema-v2 `host.username` field (e.g. `john.doe`) has been replaced with
  `host.organization` to match the ModelPack and Ultralytics trainer changes —
  training sessions and organization names are safe to embed in `edgefirst.json`,
  but individual usernames are not.

### [2026-06-24-rc]

#### Added

- **Explore Public Datasets section** (`discrete/workflows/tourist.md`): documents the
  landing page **Public Datasets** button and the Public Projects gallery it opens
  (Trending/Most Recent), with a table of the available public projects (Sample Projects,
  COCO Detection, COCO Instance Segmentation) and a tip on copying read-only projects to
  build on them. New `public-datasets-button.jpg` asset added.
- **Studio Apps dashboard expanded** (`studio/apps.md`): reframed the page as a
  catalog, clarified that apps are launched from their workflow (not the Apps
  page), and added per-app sections for the EdgeFirst Profiler, Validator, and the
  TFLite, Neutron, TensorRT, Ara2, and Hailo Converter Apps with links to their
  conversion pages; refreshed `apps-page.png`.
- **Browser Support section** (`studio/index.md`): recommends Chromium-based
  browsers and adds a bug admonition noting Firefox sliders are not yet operational.
- **Markdown Lint section** (`README.md`): documents running
  `npx --yes markdownlint-cli2@0.13.0 "docs/**/*.md"` locally, what it checks
  (the rules in `.markdownlint.json`), and why it mirrors the CI lint step.
- **Markdownlint configuration** (`.markdownlint.json`): tuned the rule set to the
  project's MkDocs Material conventions — 4-space nested-list indent (`MD007`),
  an `allowed_elements` list for the inline HTML the docs rely on (`MD033`), and
  disabling rules that conflict by design (e.g. `MD013`, `MD025`, `MD029`,
  `MD034`, `MD036`, `MD041`, `MD046`, `MD051`, `MD060`).
  - Four workflow video assets (MP4) added under `getting_started/assets/workflows/`.
- **`video()` mkdocs-macro** (`macros.py`): renders an autoplaying, looping, muted
  inline `<video>` that behaves like a GIF; resolves the `<source>` URL via
  `get_relative_url` so it works under `use_directory_urls` and the versioned
  (mike) deployment, where MkDocs does not rewrite raw `<source>` URLs.
- **AGTG tutorial video** (`getting_started/assets/workflows/AGTG-tutorial.mp4`):
  new asset demonstrating the annotation workflow.
- **Jetson Orin Static IP and Wi-Fi Access Point guides**
  (`platforms/quickstart/jetson_orin/configuration/static_ip.md`,
  `wifi_ap.md`): new Configuration pages (wrapping the
  `discrete/platforms/orin_static_ip.md` and `orin_wifi_accesspoint.md`
  fragments) with matching `.nav.yml` entries.

#### Changed

- **Mermaid diagram node colors** (`getting_started/workflows/index.md`,
  `platforms/index.md`): inline `classDef` fills now use a 50% alpha (8-digit hex)
  so persona, journey, and platform diagrams stay legible in both the light and
  slate (dark) schemes.
- **Workflow GIFs converted to MP4**: six animated GIFs (auto-labelling,
  model-optimization, 3D perception, profiler, AGTG-tutorial, and
  `perception/dev/examples` boxes2d tracking) re-encoded as H.264 MP4 via the new
  `video()` macro, shrinking the documentation media payload from ~156 MB to
  ~8.8 MB to keep the GitHub Pages deploy within its size/time limits.
- **`*.mp4` and `*.gif` tracked with Git LFS** (`.gitattributes`) to manage large
  media assets efficiently and avoid GitHub file size warnings; stale
  individual model-file LFS rules removed.
- **Spelling standardized to American English** across the docs tree
  (`colour`/`grey`/`centre`/`honour` -> `color`/`gray`/`center`/`honor` in
  the calibration, metadata, profiler, and Foxglove pages) to match the
  spellcheck `en-GB_to_en-US` dictionary.
- **`assets/known_words.txt` reorganized**: sorted case-insensitively and
  de-duplicated for predictable diffs and easier maintenance.

#### Fixed

- **Dark-mode admonition titles** (`stylesheets/extra.css`): note, tip, info, and
  warning title bars now use translucent brand-hued tints under the slate scheme
  so the near-white title text no longer washes out on the light pastel backgrounds.
- **Markdown lint violations** across the docs tree: standardised nested lists to
  4-space indentation, stripped trailing whitespace (including CRLF files),
  inserted required blank lines around lists, replaced raw `<img>` tags with the
  `figure()` macro in `models/fusion/index.md`, wrapped a bare placeholder token
  in `discrete/platforms/orin_static_ip.md`, and filled the determinable empty
  Foxglove example links in `perception/topics/camera.md` and
  `perception/topics/lidar.md`. Remaining empty links are genuine placeholders
  with no target yet, and the lint step stays non-blocking in CI.
- **Git LFS assets in published docs** (`.github/workflows/publish.yml`): the
  deploy workflow now checks out with `lfs: true`, so LFS-tracked images and GIFs
  resolve correctly on the published site instead of rendering as pointer files.
- **Authored typos**: `AGTG Sibebar` -> `AGTG Sidebar` (`studio/agtg.md`),
  `coffeecups` -> `coffee cups` (`platforms/quickstart/imx8mplus/deploy.md`),
  and a curly-apostrophe `you’ve` normalized to `you've` in the Orin
  static-IP guide (it was being miscounted as the misspelling `youve`).
- **Broken `export-dataset` anchor** (`studio/datasets/index.md`): repointed
  to the local heading and removed a dangling cross-tutorial link.
- **Em-dash false positives** (`platforms/configuration/index.md`): spaced the
  em-dashes so adjacent words are no longer merged into unknown tokens.

#### Removed

- **Unused model assets removed**: duplicate
  `models/modelpack/assets/coffeecup-modelpack-multitask-t-1f54.{onnx,tflite}` and
  unreferenced `models/ultralytics/assets/yolov8s-seg_full_integer_quant*.tflite`.
- **Genuine misspellings removed from `assets/known_words.txt`** (`cameara`,
  `coud`, `dopper`, `reprensentations`, `sufficent`) so the spellchecker keeps
  flagging them. These originate in the mkdocstrings-generated
  `perception/api/*.md` pages and still require a fix upstream in the
  `edgefirst.schemas` package.

### [2026-06-19-rc]

#### Added

- **Tutorials & Guides hub** (`docs/index.md`): Material grid-cards section linking
  to Dataset Tutorials, Annotations, Model Training, Profiler, User Workflows, and
  Platform Quick Starts to make instructional pages easier to discover.
- **Profiler Quick Start warning** (`profiler/quickstart.md`): note that profiling
  must run against a user-owned project — the Sample Project and any public,
  read-only project will fail with an error.
- **Profiler platform video demos** (`profiler/index.md`): embedded demo videos
  for MacBook, NXP i.MX 95, and NXP Ara240 targets.
- **Fully Automatic AGTG work-in-progress notice**
  (`datasets/tutorials/annotations/automatic.md`): bug admonition flagging fully
  automatic ground truth generation as non-operational and directing users to the
  semi-automatic workflow; expanded the related note in `annotations/index.md`.

#### Changed

- **Billing documentation updated** (`studio/user/billing.md`): rewritten for the
  redesigned Monthly Bill view (month/year selector, feature categories, Cost vs
  Charge columns, Net Usage and Grand Total); refreshed `usage-billing-page.jpg`
  and removed the unused `current-usage-section.jpg`.
- **Dataset import tutorial** (`datasets/tutorials/import.md`): converted image
  pairs to side-by-side tables and aligned the steps with the consolidated COCO
  upload flow; added and replaced import screenshots, removing superseded ones.
- **Unused assets removed**: `studio/assets/models/experiments-page.jpg`,
  `datasets/assets/annotations/automatic/agtg-propagation-completed.jpg`, and
  several superseded coco128/coco2017 import screenshots.
- **Screenshots recompressed**: login, forgot-password, navigation help-options,
  and projects screenshots optimized for web performance.

### [2026-06-18-rc]

#### Added

- **2D annotation guide** (`discrete/datasets/annotate_2d_dataset.md`): enhanced
  with AGTG server launch steps, timeout warning, video playback verification tip,
  and back-to-gallery navigation. New screenshot assets added.
- **Tourist Plus workflow** (`discrete/workflows/tourist_plus.md`): expanded with
  public datasets description and new "Browse Public Experiments" section.
- **Mobile image import screenshot** (`docs/datasets/assets/capture/mobile-image-import-fields.jpg`):
  new asset for uploading images workflow documentation.
- **AGTG tutorial GIF** (`getting_started/assets/workflows/AGTG-tutorial.gif`):
  new animated asset demonstrating annotation workflow.
- **Device compatibility note** added to `recording_on_phone.md` explaining that
  screenshots are Samsung-based and device UIs may vary across manufacturers.

#### Changed

- **Capture and management screenshots optimized** for web performance across
  `datasets/assets/capture/` and `datasets/assets/management/` directories.
- **Annotation screenshots compressed**: AGTG prompts, segment tool, propagation,
  and annotation set UI screenshots optimized for faster loading.
- **Profiler instructions** (`profiler/studio.md`): updated to use COCO dataset
  from the public COCO sample projects for more realistic profiling examples.
- **Studio "Run Pretrained Models"** (`studio/models.md`): added missing
  screenshots for improved user clarity and step-by-step guidance.
- **Workflow documentation clarified** in `discrete/datasets/uploading_*.md` and
  workflow files for improved user guidance.
- **GIF files tracked with Git LFS** (`.gitattributes` updated) to manage large
  animated assets efficiently and avoid GitHub file size warnings.
- `getting_started/assets/workflows/dataset-groups.jpg` removed (outdated asset).

### [2026-06-17-rc]

#### Added

- **EdgeFirst Client section** (`docs/client/`): new top-level documentation for
  `edgefirst-client` (CLI, dataset import pathways, seven Python tutorials, Python
  and Rust API reference). Replaces `perception/studio.md` and
  `perception/api/studio.md`; legacy `datasets/coco/import.md` removed in favour of
  `client/import.md` (COCO/LVIS CLI, EdgeFirst format, conceptual Python imports).
  Redirects added in `mkdocs.yml` (DE-2762).
- **Getting Started index** (`docs/index.md`): product intro, Quick Start workflow
  table, Profiler feature ribbon, free credits tip, and "Is EdgeFirst Studio right
  for you?" section linking to the Tourist workflow.
- **Tourist workflow** (`discrete/workflows/tourist.md`): new "Is EdgeFirst Studio
  for you?" section with four autoplaying looping videos (auto-labelling,
  model-optimization, 3D perception, profiler).
- **Free credits note** added to `index.md`, `getting_started/workflows/index.md`,
  and `studio/user/index.md` (\$50 sign-up credit + \$15/month recurring).
- **Profiler feature ribbon** (`ef-feature-ribbon` CSS component) added to
  `stylesheets/components.css` with dark-mode support and gold left-border accent.
- **"No Training Charts" note** added to `discrete/models/train_ultralytics.md`,
  `models/ultralytics/index.md`, and `models/training/vision.md` explaining that
  sessions with Enable Training disabled produce no epoch-based charts.
- **`validate_vision.md` restructured** to clearly separate cloud validation
  (ONNX/Keras/TFLite only) from on-target profiling, with a routing table and
  link to the Profiler.
- **`studio/models.md`**: ONNX-only note added to the "Running a model" section.
- **Profiler+ workflow** (`discrete/workflows/profiler_plus.md`) rewritten to use
  the Ultralytics training session include and on-target profiler validation steps
  instead of the cloud validation path.
- **Login page** (`getting_started/login.md`): rewrote the transition sentence to
  be more inviting; added PC/phone/camera context and a "Next →" footer link.
- Four workflow GIF assets added under `getting_started/assets/workflows/`.

#### Changed

- **Screenshot updates**: training, validation, and deployment screenshots
  refreshed across `models/assets/training/`, `models/assets/validation/`,
  `getting_started/assets/run_model/`, and `profiler/assets/`.
- `models/assets/deployment/run-model-button.jpg` removed (unused asset).
- `getting_started/workflows/index.md` free credits note dollar signs escaped to
  prevent arithmatex from rendering them as math delimiters.

### [2026-06-12-rc]

#### Added

- Model Zoo callout admonition added to all five converter pages
  (`tflite`, `neutron`, `tensorrt`, `ara2`, `hailo`) directing users to the
  [EdgeFirst Model Zoo on Hugging Face](https://huggingface.co/spaces/EdgeFirst/Models)
  for the latest supported model list, platform-specific validation results, and
  benchmark numbers.

### [2026-06-02-rc]

#### Added

- `mkdocs-redirects` plugin with a `redirect_maps` configuration so previously
  published documentation URLs no longer return 404 after pages were moved or
  renamed. The redirect map covers the model conversion documentation that was
  consolidated under `models/conversion/`:
  - `models/custom/neutron/` and `models/ultralytics/neutron/` →
    `models/conversion/neutron/`
  - `models/ultralytics/quantize/` and `models/modelpack/quantize/` →
    `models/conversion/`
  - `models/conversion/kinara/` → `models/conversion/ara2/` (Kinara converter
    renamed to ARA-2)
  - `models/ultralytics/npu/` and `models/modelpack/npu/` →
    `models/deployment/launcher/` (deprecated NPU on-target demos removed)
