"""Where the notes are filed: the vault's own Knowledge Watch folder, named `Work` or not
(BUG-204, ADR-v3.034)."""
import pytest

from backend import research, settings


def test_a_vault_with_no_folder_yet_gets_one_at_the_top(api):
    assert settings.vault_folder(api) == "Knowledge Watch"


@pytest.mark.parametrize("kept", ["Business/Knowledge Watch", "Work/Knowledge Watch", "Knowledge Watch"])
def test_the_folder_the_vault_has_is_used(api, tmp_path, kept):
    (tmp_path / kept).mkdir(parents=True)
    assert settings.vault_folder(api) == kept
    assert not (tmp_path / "Work").exists() or kept.startswith("Work/")


@pytest.mark.parametrize("saved", ["Work/Knowledge Watch", "Reading/Industry", "News"])
def test_a_saved_folder_is_used_as_written(api, tmp_path, saved):
    (tmp_path / "Business" / "Knowledge Watch").mkdir(parents=True)
    api.settings["vault_folder"] = saved
    assert settings.vault_folder(api) == saved


def test_research_goes_on_beside_the_topics_earlier_note(api, tmp_path):
    for kept in ("Business/Knowledge Watch", "Personal/Knowledge Watch"):
        (tmp_path / kept).mkdir(parents=True)
    category = {"id": "cloud", "name": "Cloud"}
    book = {"notes": [{"category": "cloud", "topic": "OCI",
                       "note": "Personal/Knowledge Watch/Cloud/OCI - research.md"}], "bodies": {}}
    assert research._topic_folder(api, book, category, "oci") == "Personal/Knowledge Watch/Cloud"
    assert research._topic_folder(api, book, category, "AWS") == "Business/Knowledge Watch/Cloud"
