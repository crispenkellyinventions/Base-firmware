# Tribox H5 bootstrap

**0.5.0 R2 · Hardware test build for Libre Computer Tritium H5 (ALL-H3-CC H5)**

[Download the full card image](https://github.com/crispenkellyinventions/Base-firmware/releases/download/v0.5.0-r2/Tribox-H5-0.5.0-r2.img.xz) · [Release and checksum](https://github.com/crispenkellyinventions/Base-firmware/releases/tag/v0.5.0-r2)

Use the GitHub account that can access this private repository. Wait for the green check on the [publication job](https://github.com/crispenkellyinventions/Base-firmware/actions/workflows/phone.yml) before downloading. The GitHub source archives contain build inputs. Choose the .img.xz release asset for flashing.

1. Open balenaEtcher on Windows and select **Flash from file**. Select `Tribox-H5-0.5.0-r2.img.xz` directly.
2. Select a spare microSD card (16 GB or larger recommended). Verify the target carefully, as flashing erases it. Let Etcher finish validating.
3. With power disconnected, insert the card and attach HDMI and Ethernet. Power on and scan the setup code with a phone on the same trusted network. Enter your full name, email and a new four-digit local device passcode. Choose a Wi-Fi network and enter its password, or keep your current connection. Tap **Install Tribox**. Pressing Enter on the TV skips the profile. Use only a trusted network because local setup uses unencrypted HTTP. This creates a local profile, not a cloud account.
4. For WPA2 Personal without Ethernet, attach a supported Wi-Fi adapter and USB keyboard. Type W and press Enter at the connection prompt. Enter your network name and password on the box.
5. Keep power and internet connected. Once Home opens, scan the new code for the paired remote.

The installer downloads the [pinned firmware](https://github.com/crispenkellyinventions/tribox-updater/tree/5e96c39dc8322c3de13bde7f0bbdc6d8107c85f5), verifies it and checks the automatic updater and launcher. Setup and phone controls use HTTP on your local network. The Linux base is the existing Armbian community nightly. Hardware boot, wireless, audio and HDMI have not been verified on a Tritium H5.

## Integrity

- Compressed SHA-256 `dc6d1d11d365a7d019ba16f1c0cef33debf986fdb3ac463ed9cc8949d2504dfb`
- Raw image SHA-256 `9bd0c5cab4a62de141c064133a2b65fc42d1c437d6ee1e73f3ac176bd90a645d`

The R2 workflow checks the original image, restores the phone form, reproduces the old 403 in Chrome, checks the new submission and both image digests, publishes a single private release asset and downloads it again to verify the saved bytes. No personal access token is needed in the repository.
