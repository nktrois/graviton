<p align="center"><img src="images/logo.png" width="150" alt="Graviton logo"></p>

<h1 align="center">Graviton</h1>

<p align="center"><strong>Turn a manual telescope into a computer-controlled imaging station.</strong><br>
3D-printed parts · ESP32 boards · open plans and code, free for non-commercial use</p>

<p align="center">
  <a href="https://github.com/nktrois/graviton-hardware"><img alt="Hardware: CC BY-NC-SA 4.0" src="https://img.shields.io/badge/hardware-CC_BY--NC--SA_4.0-2E54DD"></a>
  <a href="https://github.com/nktrois/graviton-software"><img alt="Software: PolyForm Noncommercial" src="https://img.shields.io/badge/software-PolyForm_Noncommercial-2E54DD"></a>
  <img alt="Status: pre-release 0.9" src="https://img.shields.io/badge/status-pre--release_0.9-E8A33D">
  <img alt="Tested on the bench and in daylight, tracking not yet validated at night" src="https://img.shields.io/badge/tested-bench_%26_daylight-1F9D55">
  <img alt="Preprint in preparation" src="https://img.shields.io/badge/preprint-in_preparation-8A8F98">
</p>

<p align="center">
  <a href="#what-you-can-build-today">Build it</a> ·
  <a href="#what-has-been-measured">Measurements</a> ·
  <a href="#what-works-today">What works</a> ·
  <a href="#preprint">Preprint</a> ·
  <a href="README.fr.md">Français</a>
</p>

<p align="center"><img src="images/graviton-mount-boomerang.gif" width="520" alt="The EQ5 mount driven by Graviton"></p>
<p align="center"><em>A manual Sky-Watcher EQ5 driven by Graviton (12× speed, forward and reverse).</em></p>

<p align="center"><img src="images/moon_mosaic.jpg" width="760" alt="The Moon, mosaic made with the Graviton telescope"></p>
<p align="center"><em><strong>First night: the Moon.</strong> Maksutov 150/1800 and ASI585MC, videos recorded with Graviton while the Moon
drifted through the field. The telescope was pointed by hand and the mosaic was assembled separately: this image does not show automatic
tracking. A narrow strip on the bottom edge comes from the live view and is less sharp.</em></p>

This first night out taught a lot: what slows down a real session, what the software must show while recording, and what
to optimize first in the tracking and the autofocus. And it already gave an image of the whole Moon.

> [!IMPORTANT]
> **Tested on the bench and in daylight. One night out so far, with the telescope pointed by hand: tracking and autofocus
> are not validated on the night sky yet.** The mechanics, both firmwares and the
> autofocus work on the real telescope. Graviton keeps growing, with more hardware and software on the way;
> what already works is shared now (CAD, ready-to-print files, firmware, software) for anyone who wants to build
> a motorized mount.
> For now Graviton runs **under supervision**: you start each move and stay next to the mount.

## What is Graviton?

Graviton is the motorization of a Sky-Watcher **Maksutov 150/1800** on a manual **EQ5** mount, designed and
printed at home. The prototype has three parts, each usable on its own:

<table>
<tr>
<td width="33%" valign="top">

### 🔭 Mount
A short NEMA 17 turns each EQ5 worm **directly**, with no belt and no gearbox. Two TMC2209 drivers give
`0.70″` per microstep. The ESP32-C6 speaks **LX200**: any planetarium or capture program can drive it.

</td>
<td width="33%" valign="top">

### 🎯 Focuser
A `28BYJ-48` turns the Maksutov's focus knob, fitted in place of the rear-cell screws, **no drilling**. The
firmware speaks **Moonlite**, recognised by NINA, ASCOM and INDI.

</td>
<td width="33%" valign="top">

### 💻 Software
A **desktop application** that drives the mount, the focuser and the camera: live preview, captures and
autofocus.

</td>
</tr>
</table>

| Complete station | Focuser on the Maksutov 150 |
| :---: | :---: |
| ![Maksutov 150 on the motorized EQ5](images/photo_setup_complet_droit.jpg) | ![Graviton focuser](images/photo_focuser_profil.jpg) |

## The Graviton application

<p align="center"><img src="images/graviton-software-demarrage.gif" width="640" alt="Graviton application start-up animation"></p>

| Focuser plate on the Maksutov | Focuser (CAD render) |
| :---: | :---: |
| <img src="images/photo_focuser_face.jpg" width="420" alt="Graviton focuser plate on the Maksutov 150"> | <img src="images/rendu_focuser.png" width="300" alt="CAD render of the Graviton focuser"> |
| **Focuser control box (CAD)** | **Start-up animation on its screen** |
| <img src="images/focuser_boitier.jpg" width="420" alt="Focuser control box: encoder, autofocus lever and OLED screen"> | <img src="images/focuser_oled_demarrage.gif" width="340" alt="Graviton animation on the focuser's 0.96 inch OLED screen"> |

One window to drive the mount, the focuser and the camera: live preview, captures and autofocus.
Installation: [graviton-software](https://github.com/nktrois/graviton-software).

**Plugins.** Drop a Python file in `Documents\Graviton\plugins` and it gets its own panel on the Plugins page,
with access to the target, the profile, the camera, the mount and the focuser. Two come with Graviton, and both
work offline: *Muon Planetary* (planet size in pixels today, sampling, suggested Barlow and capture window)
and *Muon Deep Sky* (object size against the field, mosaic if needed). A plugin that crashes is stopped without
taking the application down. How to write one is described at the top of
[`plugins.py`](https://github.com/nktrois/graviton-software/blob/main/graviton_planetaire/plugins.py).

<p align="center"><img src="images/interface.png" width="900" alt="The Graviton desktop application"></p>
<p align="center"><em>The application in simulation mode (simulated camera and Jupiter), as used for the automated tests.</em></p>

## What you can build today

Everything is in two repositories. Print settings, assembly and wiring are documented on each page.

| Repository | What is inside | License |
| --- | --- | --- |
| [**graviton-hardware**](https://github.com/nktrois/graviton-hardware) | CAD (OpenSCAD), ready-to-print STL, ESP32-C6 firmware for the mount (LX200) and the focuser (Moonlite), assembly guides | CC BY-NC-SA 4.0 (hardware), PolyForm Noncommercial (firmware) |
| [**graviton-software**](https://github.com/nktrois/graviton-software) | Desktop application (mount and focuser control, camera, autofocus), simulators and automated tests | PolyForm Noncommercial |

**The path, step by step:**

1. **Print** the mount parts in ASA (or strong PETG if your printer has no enclosure, see
   [which material](https://github.com/nktrois/graviton-hardware/blob/main/hardware/monture/eq5/README.md#which-material-and-why)),
   then the [focuser](https://github.com/nktrois/graviton-hardware/blob/main/hardware/focuser/mak150/README.md) and its [control box](https://github.com/nktrois/graviton-hardware/blob/main/hardware/focuser/boitier/README.md) in PETG.
2. **Fit** the [DEC axis](https://github.com/nktrois/graviton-hardware/blob/main/hardware/monture/eq5/axe-dec/README.md)
   and the [RA axis](https://github.com/nktrois/graviton-hardware/blob/main/hardware/monture/eq5/axe-ad/README.md)
   on the EQ5, then wire the [electronics enclosure](https://github.com/nktrois/graviton-hardware/blob/main/hardware/monture/eq5/README.md).
3. **Flash** the [mount firmware](https://github.com/nktrois/graviton-hardware/blob/main/firmware/monture/README.md)
   and the [focuser firmware](https://github.com/nktrois/graviton-hardware/blob/main/firmware/focuser/README.md).
4. **Connect** with [Graviton](https://github.com/nktrois/graviton-software), or with your usual software
   through LX200 and Moonlite.

The mount kit costs **about 60 € of parts**, filaments included (indicative estimate from the bill of materials).

| DEC axis | RA axis | Motor block |
| :---: | :---: | :---: |
| ![DEC axis fitted on the EQ5](images/photo_axe_dec.jpg) | ![RA axis fitted on the EQ5](images/photo_axe_ad.jpg) | ![Motor block](images/photo_bloc_moteur.jpg) |
| **Drive train (CAD render)** | **Electronics enclosure** | **Printed shaft-end cap** |
| ![Exploded view of the drive train](images/rendu_eclate.jpg) | ![Electronics enclosure](images/photo_boitier.jpg) | ![Printed shaft-end cap on the EQ5](images/photo_embout.jpg) |

## ⚠️ Read this before you motorize your mount

A motor does not feel when something is in the way. On an EQ5 fitted with Graviton, **the motor blocks can hit
the mount**, and the DEC motor can hit the RA motor in one zone of the sky. A move that does not stop in time
can tear the cables or break a part.

- **Survey your own limits first**, at low speed, with
  [`outils/releve_butees.py`](https://github.com/nktrois/graviton-software/blob/main/outils/releve_butees.py):
  the mount only moves **while you hold a key**, and stops as soon as you release it. Your brackets, cables and
  counterweight may not give the same limits as mine.
- **Stay next to the mount, hand on the STOP button**, during every GOTO. The firmware has no travel
  limits: the mount stops only when you stop it.
- **Route the cables with slack** around both axes, and check them after each change of setup.

<p align="center"><img src="images/eq5_travel_limits.png" width="760" alt="Map of the EQ5 travel limits: RA range at the pole and the zone where the DEC motor hits the RA motor"></p>
<p align="center"><em>Limits surveyed on my EQ5. Red: the zone where the DEC motor hits the RA motor, with a 5° margin; its lower edge is not surveyed yet.</em></p>

## How the pieces fit together

<p align="center"><img src="images/architecture-en.png" width="900" alt="Graviton architecture: motorized focuser, EQ5 mount and camera connected over USB to the Graviton desktop application"></p>
<p align="center"><em>Only what has run on the real telescope.</em></p>

## What has been measured

Everything below was measured on the real hardware, on the bench or in daylight. No tracking or
autofocus figure comes from the night sky yet.

| Test | Result |
| --- | --- |
| Mount, maximum rate (laser bench, Maksutov mounted) | no lost steps up to 360× sidereal in RA, up to 192× in DEC |
| Mount, sidereal rate (worm-shaft timing, 22 min of tracking) | worm period 598.9 s for 598.4 s expected: rate correct within about 0.1 % |
| Mount, reversal error (laser bench) | RA 824 ± 13″, DEC 1004 ± 48″ |
| Autofocus (daylight) | two runs stopped 14 and 46 steps from the reference best focus, for a focus curve 363 steps wide |
| Focuser reversal error (daylight) | 257 ± 20 steps, now absorbed by the autofocus approach |
| Mount travel limits | RA from −80.8° to +65.0° at the pole; one zone where the motor blocks touch the mount, mapped by hand |

<p align="center"><img src="images/af_day_birds_at_focus.jpg" width="640" alt="Two birds in the branches, at the focus found by the autofocus"></p>
<p align="center"><em>First light, in daylight: two birds in a tree, at the focus found by Graviton's autofocus.</em></p>

<p align="center"><img src="images/af_day_focus_curve.jpg" width="640" alt="Reference focus curve and autofocus results"></p>

**Second daylight session.** A clean focus curve on a scene that fills the frame, then ten
alternated sweeps that measure the focuser's reversal error. The autofocus now approaches the focus from the
same side every time, so this error no longer moves the result.

<p align="center"><img src="images/af_focus_curve_v2.png" width="720" alt="Focus curve: best focus 25,468 ± 3 steps, half-maximum width 271 steps"></p>

<p align="center"><img src="images/af_backlash.png" width="720" alt="Best focus approached from below and from above: reversal error 257 ± 20 steps"></p>
<p align="center"><em>Best focus found from below (blue) and from above (orange). Both drift slowly over the session; the gap between them, 257 ± 20 steps, is the reversal error.</em></p>

## What works today

- [x] Direct drive on both EQ5 axes, fitted and tested on the mount
- [x] Mount firmware (LX200) and focuser firmware (Moonlite)
- [x] Desktop application: mount, focuser, camera and autofocus
- [x] Autofocus on a real target (daylight)
- [x] Focuser backlash measured, mount travel limits surveyed

## Preprint

A preprint describing the hardware and the software is in preparation. The arXiv link and the Zenodo archive
will appear here.

> [!WARNING]
> The EQ5 has no mechanical end-stops and the firmware has no travel limits. Never leave a GOTO or an automatic
> night unattended.

## Author

Hugo Lefer, independent researcher. ORCID [0009-0005-0912-6739](https://orcid.org/0009-0005-0912-6739).
Issues and questions are welcome on each repository.
