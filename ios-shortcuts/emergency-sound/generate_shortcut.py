#!/usr/bin/env python3
"""
Generates an iPhone Shortcuts (.shortcut) file that triggers an emergency
sound/light alert and optionally texts your location to an emergency contact.

Usage:
    python3 generate_shortcut.py [output_path] [--repeats N] [--message TEXT]

The .shortcut file is Apple's WFWorkflow plist format. It is written as a
binary plist, exactly like the files the Shortcuts app itself exports.
"""

import argparse
import plistlib
import uuid


def build_workflow(repeats: int, alert_text: str) -> dict:
    repeat_group_id = str(uuid.uuid4())

    actions = [
        # 1. Explain what the shortcut does when someone views it.
        {
            "WFWorkflowActionIdentifier": "is.workflow.actions.comment",
            "WFWorkflowActionParameters": {
                "WFCommentActionText": (
                    "Emergency alert: maxes volume, flashes the light and "
                    "speaks an alert on repeat, then sends your location "
                    "by text message."
                ),
            },
        },
        # 2. Force volume to maximum so the alert can't be missed.
        {
            "WFWorkflowActionIdentifier": "is.workflow.actions.setvolume",
            "WFWorkflowActionParameters": {"WFVolume": 1.0},
        },
        # 3. Start repeat loop: flash + speak N times.
        {
            "WFWorkflowActionIdentifier": "is.workflow.actions.repeat.count",
            "WFWorkflowActionParameters": {
                "WFControlFlowMode": 0,
                "GroupingIdentifier": repeat_group_id,
                "WFRepeatCount": repeats,
            },
        },
        {
            "WFWorkflowActionIdentifier": "is.workflow.actions.flashlight",
            "WFWorkflowActionParameters": {"WFFlashlightState": "On"},
        },
        {
            "WFWorkflowActionIdentifier": "is.workflow.actions.speaktext",
            "WFWorkflowActionParameters": {
                "WFText": alert_text,
                "WFSpeakTextRate": 0.55,
                "WFSpeakTextPitch": 1.4,
            },
        },
        {
            "WFWorkflowActionIdentifier": "is.workflow.actions.flashlight",
            "WFWorkflowActionParameters": {"WFFlashlightState": "Off"},
        },
        # End repeat loop.
        {
            "WFWorkflowActionIdentifier": "is.workflow.actions.repeat.count",
            "WFWorkflowActionParameters": {
                "WFControlFlowMode": 2,
                "GroupingIdentifier": repeat_group_id,
            },
        },
        # 4. Grab current location.
        {
            "WFWorkflowActionIdentifier": "is.workflow.actions.location",
            "WFWorkflowActionParameters": {},
        },
        # 5. Send it (and the alert text) to whoever you pick when the
        #    shortcut runs -- recipients are intentionally left blank so
        #    Shortcuts prompts you to choose a contact each time.
        {
            "WFWorkflowActionIdentifier": "is.workflow.actions.sendmessage",
            "WFWorkflowActionParameters": {
                "WFMessageContent": "Emergency! I need help. My location is attached.",
                "WFRecipients": [],
            },
        },
    ]

    return {
        "WFWorkflowActions": actions,
        "WFWorkflowClientVersion": "2302.0.5",
        "WFWorkflowMinimumClientVersion": 900,
        "WFWorkflowMinimumClientVersionString": "900",
        "WFWorkflowIcon": {
            "WFWorkflowIconStartColor": 4271458815,  # red
            "WFWorkflowIconGlyphNumber": 59511,       # exclamation mark
        },
        "WFWorkflowTypes": ["WatchKit", "NCWidget"],
        "WFWorkflowInputContentItemClasses": [
            "WFAppStoreAppContentItem",
            "WFArticleContentItem",
            "WFContactContentItem",
            "WFDateContentItem",
            "WFEmailAddressContentItem",
            "WFFolderContentItem",
            "WFGenericFileContentItem",
            "WFImageContentItem",
            "WFiTunesProductContentItem",
            "WFLocationContentItem",
            "WFDCMapsLinkContentItem",
            "WFAVAssetContentItem",
            "WFContentItem",
            "WFPDFContentItem",
            "WFPhoneNumberContentItem",
            "WFRichTextContentItem",
            "WFSafariWebPageContentItem",
            "WFStringContentItem",
            "WFTextContentItem",
            "WFURLContentItem",
        ],
        "WFWorkflowImportQuestions": [],
        "WFWorkflowHasShortcutInputVariables": False,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "output",
        nargs="?",
        default="Emergency Sound.shortcut",
        help="Path to write the .shortcut file to.",
    )
    parser.add_argument(
        "--repeats",
        type=int,
        default=8,
        help="How many flash+speak cycles to run (default: 8).",
    )
    parser.add_argument(
        "--message",
        default="Emergency! Emergency! I need help!",
        help="Phrase spoken aloud on each cycle.",
    )
    args = parser.parse_args()

    workflow = build_workflow(args.repeats, args.message)

    with open(args.output, "wb") as f:
        plistlib.dump(workflow, f, fmt=plistlib.FMT_BINARY)

    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
