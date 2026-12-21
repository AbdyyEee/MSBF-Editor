# Previewing MSBT Messages & External MSBFs

<!-- TOC -->

* [Previewing MSBT Messages & External MSBFs](#previewing-msbt-messages--external-msbfs)
    * [Autodetection](#autodetection)
        * [UMSBT Languages](#umsbt-languages)
    * [MSBT Override](#msbt-override)

<!-- TOC -->

MSBF Editor supports displaying text from MSBT files on message nodes and resolving jump node targets with their MSBF
files. Below is a guide that covers methods to preview these features:

## Autodetection

MSBF Editor supports dynamically detecting which files correspond to each message and jump node. To utilize this
feature, the following is required:

- A configuration must be loaded
- Path to your MSBT files has been set (`Message > Set source path`)
- The right Project has been selected.

All presets should work by default, but for custom ones ensure `source_files` is a valid list of files defined. Any
files that could not be found will be grayed out, preventing selection.

MSBT text and editing preview

<p align="center">
  <img src="../screenshots/docs/message_1.png" alt="Overview" /><br>
  <sub>MSBT text and editing preview</sub>
</p>


<p align="center">
  <img src="../screenshots/docs/message_2.png" alt="Overview" /><br>
  <sub>External jump and MSBF editing</sub>
</p>

Double-clicking a jump node will load the target. If the target is an external jump, the editor will prompt you to load
that file before selecting it.

### UMSBT Languages

To get autodetection to work with UMSBT files, a `umsbt_languages` key must be defined in the configuration, then you
may set the language via the `Config` tab.

![img.png](../screenshots/docs/message_3.png)

## MSBT Override

You may explicitly override the MSBT to utilize for the current file via `Message > Set MSBT Override`. All message
nodes in the file will display text from that MSBT only.

For UMSBT files, the editor will prompt you to select an MSBT from the archive. If a config is loaded and
`umsbt_languages`
is defined, the filenames will be mapped to their language.

> [!WARNING]
> Only utilize MSBT override if you are certain the file references a single MSBT or inaccurate data may display!

