# GeoSteer — Well Placement Studio

A browser-only, deterministic 2D geosteering training prototype. No dependencies, accounts, API keys or installation. Open `index.html` with `engine.js` in the same folder. For GitHub Pages, upload the repository files, then select Settings → Pages → Deploy from a branch → main / root. The separate single-file build is also available.

## Controls
The workspace opens at landing in the rolling sandstone practice scenario. Reset starts at landing; 30s demo runs 100 survey steps at a nominal 300 ms interval (actual duration depends on the browser). Fullscreen hides nonessential export controls.
Choose a scenario, select manual or model-based copilot mode, and run or single-step. In manual mode Up and Down adjust the target inclination by one degree, Hold sets the target to the current inclination, and the slider or a click ahead of the bit sets a target. The controller approaches the target under the same dogleg limit, then holds it. The dashed line previews the selected steering path. Practice speed is 1.2 seconds per 10 m step. Near-bit view zooms the cross-section. Reveal truth toggles the procedural geological boundaries; truth scoring remains visible for training. CSV and JSON report exports include synthetic measurements and survey stations.

## Model and limits
- Local lateral MD begins at landing; fixed azimuth, 2D minimum-curvature surveys, 10 m steps, 3°/30 m DLS cap, 82–98° inclination command limits.
- Three deterministic geological scenarios. Synthetic GR and RT are facies proxies with noise, not electromagnetic forward modeling. Idealized signed vertical boundary observations have 18 m range; scalar Kalman-like horizon updates use a procedural prior. Uncertainty is heuristic. The copilot evaluates three steering commands over 50 m against estimated horizons only; it is not an LLM and does not use hidden truth.
- In-zone footage is approximated via 1 m sub-sampling of the true synthetic trajectory. No field calibration, drilling mechanics, pressure, torque/drag, full 3D, actual LWD response, LAS import, authentication, backend, or field safety workflow. Not suitable for operational decisions.

## Test
Run `node test.js`. Tests check reproducibility, completion, finite state, valid boundaries, DLS limits, straight survey and score bounds. These are software checks on synthetic inputs, not engineering validation.

## Technical reading
- Real-Time Automated Geosteering Interpretation Combining Log Interpretation and 3D Horizon Tracking (2024), https://www.mdpi.com/2076-3263/14/3/71
- Geosteering horizontal wells enhances production in Middle East field, https://www.ogj.com/exploration-development/reserves/article/17236627/geosteering-horizontal-wells-enhances-production-in-middle-east-field (background; site path may redirect)

## Streamlit Community Cloud
Deploy this repository with branch `main` and entrypoint `app.py` at https://share.streamlit.io/. The Streamlit wrapper embeds the original HTML and JavaScript engine with no separate web host. For local use: `pip install -r requirements.txt` followed by `streamlit run app.py`. Browser fullscreen permissions can differ in an embedded frame; use browser fullscreen if needed.
