"""Validate synthetic outcomes, including the persistent result, not process exit alone."""
import json
import sys


def check(mode, text):
    if mode == 'core':
        d = json.loads(text)
        gate = d['5_action_gate']
        tests = {
            'authentication': d['1_auth_and_discovery']['invalid_key_rejected'] is True,
            'exact': d['2_exact_and_forecast']['exact'] == '£420000',
            'forecast': d['2_exact_and_forecast']['dated_forecast'].startswith('1 month (2025-09): 28.000000.'),
            'missing observation': d['3_defensive_rejection']['status'] == 400,
            'fixture source': 'nl_rotterdam_teu_monthly' in d['4_approved_research']['rotterdam_cross_domain'],
            'action': (gate['without_grant'], gate['after_lost_ack'], gate['after_readback_reconcile'], gate['total_dispatches']) == ('denied', 'uncertain', 'verified', 1),
            'rollback': d['6_strategy_reuse_and_rollback']['exact_rollback_match'] is True,
            'audit': d['7_redacted_audit']['secret_or_prompt_leaked'] is False and d['7_redacted_audit']['events'] > 0,
        }
    elif mode == 'worker':
        wave, record = [json.loads(line) for line in text.splitlines() if line.strip()]
        job, = wave['results']
        tests = {
            'execution': wave['ok'] is True and job['ok'] is True and job['id'] == 'square-12' and job['output'] == 12 ** 2,
            'ledger': job == record['result'] and record['id'] == job['id'] and record['kind'] == 'wasm',
            'identity': record['wave'] == wave['wave'] and record['attempt'] == job['attempt'],
        }
    else:
        raise SystemExit('Usage: python3 check.py core|worker < result.json')
    failed = [name for name, ok in tests.items() if not ok]
    if failed:
        raise SystemExit('Failed: ' + ', '.join(failed))
    print(f'{mode}: {len(tests)} checks passed')


if __name__ == '__main__':
    check(sys.argv[1] if len(sys.argv) == 2 else '', sys.stdin.read())
