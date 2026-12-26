# Tribox H5 bootstrap

**0.5.0 R4 · Hardware test build for Libre Computer Tritium H5 (ALL-H3-CC H5)**

[Download the full card image](https://github.com/crispenkellyinventions/Base-firmware/releases/download/v0.5.0-r4/Tribox-H5-0.5.0-r4.img.xz) · [Release and checksum](https://github.com/crispenkellyinventions/Base-firmware/releases/tag/v0.5.0-r4)

Use the GitHub account that can access this private repository. Wait for the green check on the [publication job](https://github.com/crispenkellyinventions/Base-firmware/actions/runs/51886480008) before downloading. The GitHub source archives contain build inputs. Choose the .img.xz release asset for flashing.

1. Open balenaEtcher on Windows and select **Flash from file**. Select `Tribox-H5-0.5.0-r4.img.xz` directly.
2. Select a spare microSD card (16 GB or larger recommended). Verify the target carefully, as flashing erases it. Let Etcher finish validating.
3. With power disconnected, insert the card and attach HDMI and Ethernet. Power on and scan the setup code with a phone on the same trusted network. Enter your full name, email and a new four-digit local device passcode. Choose a Wi-Fi network and enter its password, or keep your current connection. Tap **Install Tribox**. Pressing Enter on the TV skips the profile. Use only a trusted network because local setup uses unencrypted HTTP. This creates a local profile, not a cloud account.
4. For WPA2 Personal without Ethernet, attach a supported Wi-Fi adapter and USB keyboard. Type W and press Enter at the connection prompt. Enter your network name and password on the box.
5. Keep power and internet connected. Once Home opens, scan the new code for the paired remote.

The installer downloads [Tribox firmware 0.5.1 directly](https://github.com/crispenkellyinventions/tribox-updater/releases/tag/v0.5.1), verifies it and checks the automatic updater and launcher. Setup and phone controls use HTTP on your local network. The Linux base is the existing Armbian community nightly. Hardware boot, wireless, audio and HDMI have not been verified on a Tritium H5.

## Recovery and verification

R4 records successful package installation and accepts 0.5.1 or newer if setup needs to resume. It installs the Home startup repair directly, preserving the existing R3 boot and Wi-Fi setup. ARM64 installation, profile creation, service activation, and real Home rendering on a virtual display passed. The compressed image was downloaded again and verified. Physical H5 operation remains unverified.

For an existing R3 installation that has reached package installation, the [0.5.1 updater release](https://github.com/crispenkellyinventions/tribox-updater/releases/tag/v0.5.1) can recover Home startup. From an authenticated shell, `sudo systemctl start tribox-update.service` triggers the updater without a power cycle. Do not interrupt an installation actively writing packages. The [R3 image](https://github.com/crispenkellyinventions/Base-firmware/releases/tag/v0.5.0-r3) remains available for recovery.

- Compressed SHA-256 `d98885a14fa9a1ae9b6ed32d0cd9efaba0e3d7f42c4024a20951fa9ad73c21b7`
- Raw image SHA-256 `6cc3ba6f419f49872b4e37fb3ec99303e64e86fee18878b50dbd0678e832d601`
