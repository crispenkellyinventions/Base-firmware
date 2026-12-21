# Tribox H5 bootstrap

**0.5.0 · Hardware test build for Libre Computer Tritium H5 (ALL-H3-CC H5)**

[Download the full card image](https://github.com/crispenkellyinventions/Base-firmware/releases/download/v0.5.0/Tribox-H5-0.5.0.img.xz) · [Release and checksum](https://github.com/crispenkellyinventions/Base-firmware/releases/tag/v0.5.0)

Use the GitHub account that can access this private repository. Wait for the green check on the [publication job](https://github.com/crispenkellyinventions/Base-firmware/actions/workflows/h5.yml) before downloading. The image is 353,168,048 bytes. The GitHub source archives contain build inputs. Choose the .img.xz release asset for flashing.

1. Open balenaEtcher on Windows and select **Flash from file**. Select `Tribox-H5-0.5.0.img.xz` directly.
2. Select a spare microSD card (16 GB or larger recommended). Verify the target carefully, as flashing erases it. Let Etcher finish validating.
3. With power disconnected, insert the card and attach HDMI and Ethernet. Power on and scan the setup code with a phone on the same trusted network. Select **Install Tribox** or use Enter on a USB keyboard.
4. For WPA2 Personal without Ethernet, attach a supported Wi-Fi adapter and USB keyboard. Type W and press Enter at the connection prompt. Enter your network name and password on the box.
5. Keep power and internet connected. Once Home opens, scan the new code for the paired remote.

The installer downloads the [pinned firmware](https://github.com/crispenkellyinventions/tribox-updater/tree/5e96c39dc8322c3de13bde7f0bbdc6d8107c85f5), verifies it and checks the automatic updater and launcher. Setup and phone controls use HTTP on your local network. The Linux base is the existing Armbian community nightly. Hardware boot, wireless, audio and HDMI have not been verified on a Tritium H5.

## Integrity

- Compressed SHA-256 `5bc8fefc35d59b37e5c3a219859b94f57133b3e2d86f4041fab07ff138b5010b`
- Raw image SHA-256 `e5cf698b569fd6b2e119ccbcd524726fb279aa789ca7d679532ead99591bc42a`

The workflow joins the stored blocks, verifies both digests, publishes a single private release asset and downloads it again to verify the saved bytes. No personal access token is needed in the repository.
