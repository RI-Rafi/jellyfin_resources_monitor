# Jellyfin Resource Monitor

Resource Monitor 1.0.0.8 is a third-party plugin for **Jellyfin Server 12.4**. It shows CPU, RAM, network activity, and optional disk read speed in the Jellyfin Web header. The widget runs in Jellyfin Web in a browser. GPU readings are currently unavailable.

## Install through Jellyfin

1. Sign in to Jellyfin Web as an administrator.
2. Open **Dashboard → Plugins → Manage Repositories**, then add a repository named **Jellyfin Resource Monitor**.
3. Paste this repository URL and save.

   ```text
   https://raw.githubusercontent.com/RI-Rafi/jellyfin_resources_monitor/main/manifest.json
   ```

4. Go back to **Plugins → Available**, open **Jellyfin Resource Monitor**, and install **1.0.0.8**.
5. Restart Jellyfin. Open **Plugins → Installed → Jellyfin Resource Monitor → Settings** and check **Enable monitor** and **Enable top bar widget**. Return to the Jellyfin Web home page. Metrics are restricted to administrators by default.

Enable **Disk read speed** under **Metrics** if you want it shown. Under **Appearance → Throughput units**, choose **Auto**, **Mbps**, or **MBps**, then save.

If the header is blank after an update, open **DevTools → Network** in Chrome or Edge, check **Disable cache**, and reload with DevTools open. Once the readings appear, uncheck **Disable cache** and close DevTools.

## Downloads

- [Installable plugin ZIP](packages/Jellyfin.Plugin.ResourceMonitor_1.0.0.8.zip)
- [Source and build scripts for this version](source/Jellyfin.Plugin.ResourceMonitor_1.0.0.8-source.zip)

The plugin is licensed [GPL-3.0-only](LICENSE).
