# Security Awareness 2026

3D Control Systems, Inc.  
Runtime: **21:15**  
Picture: **1920 × 1080, 25 frames per second**  
Narration: **Annie – Lifelike, English AI voice from HeyGen**

## GitHub Pages deployment

The deployment target is the personal repository **`mikkyornyx/security-awareness-2026`**. The expected URL after successful publication is **https://mikkyornyx.github.io/security-awareness-2026/**. This README identifies the target; GitHub's deployment status and Pages settings establish whether the site is live. No custom-domain configuration is included.

Publishing uses **GitHub Actions**. The workflow at `.github/workflows/pages.yml` assembles the existing static site and deploys `_site` through GitHub's official Pages actions. There is no JavaScript dependency installation or video encoding step.

### Why the source video is split

GitHub's browser uploader limits each file to 25 MiB. The original 72,649,165-byte MP4 therefore appears in this repository as nine flat `.part-00` through `.part-08` files, each no larger than 8 MiB. This split exists solely to allow browser upload. The video, narration, captions and duration are unchanged.

`video_parts.json` records the exact original size and SHA-256, each part's size and SHA-256, and the static assets to publish. The standard-library script `build_site.py` validates those files, reconstructs the exact original MP4, and copies only the intended viewing assets into `_site`. It refuses to publish mismatched data. No recordings are regenerated or downloaded.

The original MP4 SHA-256 is:

```text
ae5dac058490a76f8b86e18358812d6d5ef2f54c2590d1437e36f43f7443f345
```

Standard GitHub Pages sites are publicly accessible, including the video, transcript, reporting mailbox and linked company quiz. A private repository alone does not make the Pages site private. The optional practice exercise scores answers in the page; it does not authenticate viewers or record training completion.

## Watch the training

Extract the complete package into one folder, then open **index.html** in a modern browser. Keep the video, captions, poster and HTML files together. The player offers chapter navigation, captions, playback speed, the full transcript and ten optional practice questions.

You can also open **Security_Awareness_2026.mp4** directly in a video player. If a browser prevents local media playback, use the MP4 directly or place the complete folder on your approved internal web server. No external scripts, fonts or analytics are required by the companion player.

## Publish or update the site

1. Upload this directory's small root files to `mikkyornyx/security-awareness-2026` on `main`, then upload and commit the video parts in batches of at most two files (16 MiB) each. Preserve the filenames. Do not upload a local `_site` directory.
2. Add the supplied workflow as **`.github/workflows/pages.yml`**.
3. In **Settings → Pages → Build and deployment**, select **GitHub Actions** as the source.
4. Run the **Deploy Security Awareness 2026** workflow, or push a subsequent commit to `main`. The workflow also supports a manual `workflow_dispatch` run.
5. After GitHub reports a successful deployment, open the URL from the deployment and verify video playback, captions, chapter navigation and the practice questions.

The workflow validates and assembles the site with:

```bash
python3 build_site.py
```

For a local check without placing output inside the upload directory:

```bash
python3 build_site.py --output ../security-awareness-preview
```

The output directory must not already contain files. The Pages artifact contains the full MP4 and the intended viewing assets, not the source parts, manifest, build script or production project.

Subsequent commits to `main` trigger publication through the workflow. Use GitHub's successful deployment result as the authority for the live URL and status.

## Captions and transcript

English captions are provided as **Security_Awareness_2026.vtt** and **Security_Awareness_2026.srt**. The MP4 also contains a selectable subtitle track. The browser player uses the VTT track and includes a local fallback for browsers that restrict file-based caption loading. Enable or disable captions through the player controls.

The captions are selectable; they are not permanently printed into the picture. Enable one caption track at a time. The complete narration is also available in **transcript.html** for reading or printing and **transcript.txt** for plain-text access.

## Practice and completion

The ten questions in **index.html** are an optional practice exercise. The page shows a score and explanations, but it does not collect a name or email address, transmit answers, save results, or register formal training completion. Results remain in the current page. There is no pass/fail threshold.

The existing company quiz is linked separately:

https://forms.gle/MjnrYFY42cHwkG7P7

For formal attendance or completion records, assign the video and quiz through the company's existing authenticated learning or assessment process. This package does not implement SCORM, xAPI or LMS completion reporting.

## Company contact details

Reporting mailbox retained from the supplied training: **security-spoc@3dprinteros.com**.

The reporting mailbox and company quiz address were carried over from the supplied 2025 deck. When assigning the 2026 course, confirm that these are the intended operational contacts and quiz. The approved narration directs employees to follow company policies and approved tools; it does not establish a new company policy.

## Chapters

| Start | Chapter |
| --- | --- |
| 0:00 | Welcome |
| 1:24 | Pause and verify |
| 2:05 | Messages, links and QR codes |
| 4:02 | Protect your sign-ins |
| 5:54 | Passwords and recovery |
| 7:16 | Malware and ransomware |
| 10:01 | Devices and physical security |
| 11:28 | Remote work and mobile security |
| 13:40 | Protect company information |
| 15:05 | Use AI safely |
| 15:57 | Impersonation and payment fraud |
| 17:17 | Report and respond |
| 18:42 | Put it into practice |

## What is included

| File | Purpose |
| --- | --- |
| index.html | Browser player, chapters, transcript and optional practice exercise |
| Security_Awareness_2026.mp4 | Complete narrated video |
| Security_Awareness_2026.vtt | English captions for web players |
| Security_Awareness_2026.srt | English captions for platforms and video players |
| poster.jpg | Video poster image |
| transcript.html | Readable and printable transcript with chapter timestamps |
| transcript.txt | Plain-text transcript with chapter timestamps |
| sources.json | Reference source register and content guidance |
| README.md | Playback, publishing and administration instructions |

## Content and source provenance

The course uses the topic coverage and company details from the supplied **3DControlSystems Awareness Training.pptx**, whose cover identifies the previous version as 2025. The company logo is reused from that supplied deck.

The 2026 narration and teaching graphics are original. The deck contained links to Wizer-related video material on Google Drive, but those external clips were not viewed, transcribed, copied or included in this video. This is a new course covering the same teaching subjects and the approved 2026 additions.

The English voice is AI-generated using the approved **Annie – Lifelike** voice. It is not a recording of a company employee or a clone of a supplied person's voice. The approved script is preserved in the transcript.

Reference materials used for the updated guidance are recorded in **sources.json**. These include:

- [FTC: How To Recognize and Avoid Phishing Scams](https://consumer.ftc.gov/articles/how-recognize-avoid-phishing-scams)
- [FTC: Scammers hide harmful links in QR codes to steal your information](https://consumer.ftc.gov/consumer-alerts/2023/12/scammers-hide-harmful-links-qr-codes-steal-your-information)
- [NIST: NIST SP 800-63B-4: Authentication and Authenticator Management](https://pages.nist.gov/800-63-4/sp800-63b.html)
- [CISA: Implementing Phishing-Resistant MFA](https://www.cisa.gov/sites/default/files/publications/fact-sheet-implementing-phishing-resistant-mfa-508c.pdf)
- [Microsoft: Unmasking EvilTokens: Getting to the root of device code phishing](https://www.microsoft.com/en-us/security/blog/2026/09/22/unmasking-eviltokens-getting-to-the-root-of-device-code-phishing/)
- [FBI IC3: Criminals Use Generative Artificial Intelligence to Facilitate Financial Fraud](https://www.ic3.gov/psa/2024/psa241203)
- [UK NCSC: The hidden risks of shadow AI](https://www.ncsc.gov.uk/blogs/the-hidden-risks-of-shadow-ai)
- [CISA, FBI, NSA and MS-ISAC: #StopRansomware Guide (October 2023), Part 2 response checklist](https://www.ic3.gov/CSA/2023/231019.pdf)
- [UK NCSC: Top tips for staying secure online: Protect your devices](https://www.ncsc.gov.uk/collection/top-tips-for-staying-secure-online/protect-your-devices)
- [FTC: Are Public Wi-Fi Networks Safe? What You Need To Know](https://consumer.ftc.gov/articles/are-public-wi-fi-networks-safe-what-you-need-know)
- [FTC: How to spot a CAPTCHA scam](https://consumer.ftc.gov/consumer-alerts/2026/06/how-spot-captcha-scam)
- [Microsoft Learn: Revoke user access in an emergency in Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access)
- [Microsoft: Respond to a compromised cloud email account](https://learn.microsoft.com/en-us/defender-office-365/responding-to-a-compromised-email-account)
- 3D Control Systems, Inc.: 3DControlSystems Awareness Training.pptx (uploaded 2025 course)

## Review record

Chapter and scene timestamps come from the completed production timeline. Phrase-level caption timings derive from the character-level alignment returned for the generated HeyGen audio; the approved wording is retained. Audio listening was unavailable in this environment, so pronunciation, voice quality and the actual word-for-word spoken delivery were not independently listened to or transcribed. Review company-specific pronunciation and the course's fit with operational policies as part of your normal training release process.
