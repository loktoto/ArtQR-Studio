# ArtQR Studio example gallery

[ArtQR Studio](../../README.md) · [Compare QR tools](COMPARISON.md) · [Documentation](../README.md)

## Eiffel Tower in two styles

Each QR encodes the [official Eiffel Tower website](https://www.toureiffel.paris/en). The codes were exported by ArtQR Studio and decoded from the saved files.

| Original photograph | Photo Fusion | Clean Artistic |
| :---: | :---: | :---: |
| <img src="../images/examples/eiffel-tower-photo.jpg" width="192" alt="Eiffel Tower photograph from the Champ de Mars"> | <img src="../images/examples/eiffel-tower-qr.png" width="240" alt="Photo Fusion QR with the tower blended into navy dots"> | <img src="../images/examples/eiffel-tower-clean.png" width="240" alt="Clean Artistic QR in navy with a warm paper background"> |
| [JPEG source](../images/examples/eiffel-tower-photo.jpg) | [1024 px PNG](../images/examples/eiffel-tower-qr.png) | [1024 px PNG](../images/examples/eiffel-tower-clean.png) · [Vector SVG](../images/examples/eiffel-tower-clean.svg) |

**Photo Fusion** uses Bubbles, Leaf finder corners, navy foreground, and a gallery frame. Crop the photo so the Eiffel Tower fills the QR's center and set the photo blend to 87%. ZBar and ZXing-C++ decoded the saved PNG at 1024, 512, 320 and 256 px wide. OpenCV missed this styled export in the test.

**Clean Artistic** uses Classic, square finder corners, navy foreground, paper background, the same caption, and a four-module quiet zone. OpenCV and ZBar decoded the PNG and rasterized SVG at 960, 512, 320 and 256 px wide. This version was generated and saved in an offline browser.

Photo by NYC-Man2026. The fused artwork crops and blends the photograph. [Original photograph](https://commons.wikimedia.org/wiki/File:Eiffel_Tower_from_the_Champ_de_Mars_under_a_clear_blue_sky,_Paris.jpg) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## Inside the editor

| Desktop workspace | Mobile preview |
| :---: | :---: |
| <a href="../images/screenshots/desktop.jpg"><img src="../images/screenshots/desktop.jpg" width="565" alt="Desktop editor showing finder controls, palettes and a live Photo Fusion preview"></a> | <a href="../images/screenshots/mobile.jpg"><img src="../images/screenshots/mobile.jpg" width="170" alt="Dark mobile preview with contrast guidance and download controls"></a> |

[Verify your own export](../TESTING.md#verify-before-publishing)
