# Jellyfin Resource Monitor

Resource Monitor 1.0.1.3 is a third-party plugin for **Jellyfin Server 12.4**. It shows CPU, RAM, CPU temperature when available, network activity, and optional disk read speed in the Jellyfin Web header. The widget runs in Jellyfin Web in a browser. On Windows with a compatible WDDM driver, it also shows dedicated and integrated GPU utilization.

## Install through Jellyfin

1. Sign in to Jellyfin Web as an administrator.
2. Open **Dashboard → Plugins → Manage Repositories**, then add a repository named **Jellyfin Resource Monitor**.
3. Paste this repository URL and save.

   ```text
   https://raw.githubusercontent.com/RI-Rafi/jellyfin_resources_monitor/main/manifest.json
   ```

4. Go back to **Plugins → Available**, open **Jellyfin Resource Monitor**, and install **1.0.1.3**.
5. Restart Jellyfin. Open **Plugins → Installed → Jellyfin Resource Monitor → Settings** and check **Enable monitor** and **Enable top bar widget**. Return to the Jellyfin Web home page. Metrics are restricted to administrators by default.

For updates, select the newer version in Jellyfin’s plugin catalog and restart the server once. Jellyfin installs each new version in its own folder and keeps your plugin settings.

Enable **Disk read speed** under **Metrics** if you want it shown. Under **Appearance → Throughput units**, choose **Auto**, **Mbps**, or **MBps**, then save.

**Compact layout** reduces the space used by the header widget. **Show icons** replaces the CPU, RAM, and Disk read labels with icons and is off on a fresh install.

**CPU temperature** is listed under **Metrics** and appears after CPU and RAM in the header when a reading is available. Linux uses CPU sensors exposed in sysfs. On Windows, the plugin reads sensors through the bundled Libre Hardware Monitor library, so you can close the desktop app and its web server. Install [PawnIO](https://pawnio.eu/) separately if it is missing. The Jellyfin service account needs access to the driver.

If the header is blank after an update, open **DevTools → Network** in Chrome or Edge, check **Disable cache**, and reload with DevTools open. Once the readings appear, uncheck **Disable cache** and close DevTools.

## Downloads

- [Installable plugin ZIP](packages/Jellyfin.Plugin.ResourceMonitor_1.0.1.3.zip)
- [Source and build scripts for this version](source/Jellyfin.Plugin.ResourceMonitor_1.0.1.3-source.zip)

Click **GPU Utilization (Integrated)** in the header to expand its 3D, video decoder, and video encoder readings. Available engines depend on the graphics driver. Linux GPU readings remain unsupported.

The plugin is licensed [GPL-3.0-only](LICENSE).

## Preparing a release

Bump the four-part project version, build the installable ZIP with the source package’s `scripts/package.sh`, and archive the matching source. From this catalog checkout on Linux or macOS, run `python3 scripts/add-release.py PACKAGE.zip SOURCE.zip "Release notes"`. The command checks the version and startup DLL list, copies both archives, and adds the package checksum to the catalog. Update the download links above and commit the catalog and both archives together.
