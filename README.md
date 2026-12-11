# Jellyfin Resource Monitor

Resource Monitor 1.0.1.1 is a third-party plugin for **Jellyfin Server 12.4**. It shows CPU, RAM, CPU temperature when available, network activity, and optional disk read speed in the Jellyfin Web header. The widget runs in Jellyfin Web in a browser. On Windows with a compatible WDDM driver, it also shows dedicated and integrated GPU utilization.

## Install through Jellyfin

1. Sign in to Jellyfin Web as an administrator.
2. Open **Dashboard → Plugins → Manage Repositories**, then add a repository named **Jellyfin Resource Monitor**.
3. Paste this repository URL and save.

   ```text
   https://raw.githubusercontent.com/RI-Rafi/jellyfin_resources_monitor/main/manifest.json
   ```

4. Go back to **Plugins → Available**, open **Jellyfin Resource Monitor**, and install **1.0.1.1**.
5. Restart Jellyfin. Open **Plugins → Installed → Jellyfin Resource Monitor → Settings** and check **Enable monitor** and **Enable top bar widget**. Return to the Jellyfin Web home page. Metrics are restricted to administrators by default.

Enable **Disk read speed** under **Metrics** if you want it shown. Under **Appearance → Throughput units**, choose **Auto**, **Mbps**, or **MBps**, then save.

**Compact layout** reduces the space used by the header widget. **Show icons** replaces the CPU, RAM, and Disk read labels with icons and is off on a fresh install.

**CPU temperature** is listed under **Metrics** and appears after CPU and RAM in the header when a reading is available. Linux uses CPU sensors exposed in sysfs. On Windows, run [Libre Hardware Monitor](https://github.com/LibreHardwareMonitor/LibreHardwareMonitor) on the Jellyfin server and start its web server on port 8085. The plugin reads `http://127.0.0.1:8085/data.json`. Select `127.0.0.1` as the listen address if your Libre Hardware Monitor version offers it, and keep port 8085 closed to inbound network traffic.

If the header is blank after an update, open **DevTools → Network** in Chrome or Edge, check **Disable cache**, and reload with DevTools open. Once the readings appear, uncheck **Disable cache** and close DevTools.

## Downloads

- [Installable plugin ZIP](packages/Jellyfin.Plugin.ResourceMonitor_1.0.1.1.zip)
- [Source and build scripts for this version](source/Jellyfin.Plugin.ResourceMonitor_1.0.1.1-source.zip)

Click **GPU Utilization (Integrated)** in the header to expand its 3D, video decoder, and video encoder readings. Available engines depend on the graphics driver. Linux GPU readings remain unsupported.

The plugin is licensed [GPL-3.0-only](LICENSE).
