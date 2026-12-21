# Tribox H5 bootstrap

**0.5.0 R3 · Hardware test build for Libre Computer Tritium H5 (ALL-H3-CC H5)**

[Download the full card image](https://github.com/crispenkellyinventions/Base-firmware/releases/download/v0.5.0-r3/Tribox-H5-0.5.0-r3.img.xz) · [Release and checksum](https://github.com/crispenkellyinventions/Base-firmware/releases/tag/v0.5.0-r3)

Use the GitHub account that can access this private repository. Wait for the green check on the [publication job](https://github.com/crispenkellyinventions/Base-firmware/actions/workflows/r3.yml) before downloading. The GitHub source archives contain build inputs. Choose the .img.xz release asset for flashing.

1. Open balenaEtcher on Windows and select **Flash from file**. Select `Tribox-H5-0.5.0-r3.img.xz` directly.
2. Select a spare microSD card (16 GB or larger recommended). Verify the target carefully, as flashing erases it. Let Etcher finish validating.
3. With power disconnected, insert the card and attach HDMI and Ethernet. Power on and scan the setup code with a phone on the same trusted network. Enter your full name, email and a new four-digit local device passcode. Choose a Wi-Fi network and enter its password, or keep your current connection. Tap **Install Tribox**. Pressing Enter on the TV skips the profile. Use only a trusted network because local setup uses unencrypted HTTP. This creates a local profile, not a cloud account.
4. For WPA2 Personal without Ethernet, attach a supported Wi-Fi adapter and USB keyboard. Type W and press Enter at the connection prompt. Enter your network name and password on the box.
5. Keep power and internet connected. Once Home opens, scan the new code for the paired remote.

The installer downloads the [pinned firmware](https://github.com/crispenkellyinventions/tribox-updater/tree/5e96c39dc8322c3de13bde7f0bbdc6d8107c85f5), verifies it and checks the automatic updater and launcher. Setup and phone controls use HTTP on your local network. The Linux base is the existing Armbian community nightly. Hardware boot, wireless, audio and HDMI have not been verified on a Tritium H5.

## Recovery and verification

R3 records successful package installation. If a later step fails, retrying on the same R3 card skips reinstallation when the verified version is still present. Record the stage and error shown on screen. The R3 installer was tested in an isolated ARM64 filesystem and systemd container through profile creation and service activation. Physical H5 operation remains unverified.

- Compressed SHA-256 `f417e99a210e410a8f3abe5854436dc63add2b31700c6f00e3908ffb1f859835`
- Raw image SHA-256 `874158709a564f257a3302206b51c8d3b6267f0ac1dd8e05c4ecedab7146d7a9`
