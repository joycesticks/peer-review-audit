"""Generate empty tracking sheets in a new private folder outside the source tree."""
from pathlib import Path
import argparse
from retrieve import require

HEADERS = {
    "adjudications": "record_id,packet_id,specialist_id,task,decision,reason,evidence_ref,unmasking,locked_utc",
    "assignments": "paper_id,curator,screener_a,screener_b,central_1,central_2,direction_1,direction_2,placement_1,placement_2,qualification_1,qualification_2,specialist_if_needed,conflicts_checked,masks_checked,locked_utc",
    "crosswalk": "paper_id,check_id,first_request_ref,claim_ref,local_a,local_b,match_reason,packet_id,task,locked_utc",
    "decisions": "date_utc,change,owner,proposed_final_rule,rationale,effect_known,authorizer,decision,status,reference",
    "effort": "stage,role,reviewer_id,paper_id,task,minutes,cash_cost_usd,covered_by,date_utc",
    "feedback": "date_utc,source,review_type,concern,proposed_response,owner,decision,status,rationale,recorded_utc",
    "frame": "search_run_id,pmid,doi,normalized_doi,stage,candidate_rank,publication_date,received_date,policy_era,eligible,transfer_flags,first_round_present,prior_exposure,first_exclusion,history_id,retry_due_utc,source_hash",
    "locked_checks": "paper_id,check_id,found_a,found_b,central_1,central_2,central_final,direction_1,direction_2,direction_final,placement_1,placement_2,placement_final,adjudication_ref",
    "models": "stage,paper_id,check_id,task,snapshot,prompt_sha,schema_sha,input_sha,output_sha,decision,abstention_reason,evidence_ref,specialist_review,frozen_reference,reviewer_disposition,stratum,sampled,probability,input_tokens,output_tokens,cash_cost_usd,locked_utc",
    "people": "reviewer_id,proposed_role,expertise,evidence,conflicts_cleared,prior_exposure,hours_available,backup_id,confirmed_on,notes",
    "pilot_roster": "stage,pilot_rank,paper_id,first_reader,both_screens_locked,a_total,b_total",
    "qualification": "paper_id,check_id,scope_ref,title_ref,abstract_ref,conclusion_ref,rating_1,rating_2,final_label,adjudication_ref,evidence_of_editor_guidance,length_constraint,changed_scope,other_documented_reason",
    "ratings": "packet_id,task,reader_id,original_rating,rationale,evidence_ref,potential_unmasking,minutes,locked_utc",
    "rounds": "paper_id,check_id,local_id,round_number,reviewer_code,request_locator,reply_locator,status,evidence_ref,redacted,correction_ref,notes",
    "screen": "paper_id,reader_id,local_id,round_number,reviewer_code,request_id,request_locator,claim_locator,request_summary,completion_status,completion_locator,check_type,time_minutes,locked_utc",
    "secondary": "paper_id,check_id,anchor_strength,version_found,access_status,missingness_reason,redaction_type,eligibility,sensitivity_only,direction,placement,qualification,notes",
    "sources": "paper_id,document_id,source_type,url,version,source_date,retrieved_utc,permissions,file_sha256,missingness,retry_utc",
}


def generate(path):
    require(
        not path.resolve().is_relative_to(Path(__file__).resolve().parent),
        "Use a private directory",
    )
    path.mkdir(mode=0o700, parents=True, exist_ok=False)
    for name, header in HEADERS.items():
        (path / (name + ".csv")).write_text(header + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    generate(parser.parse_args().path)
