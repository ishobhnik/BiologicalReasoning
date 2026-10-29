"""Launch the selected stability experiment through PFArena's existing LLM pipeline."""
import argparse
from datetime import datetime, timezone
import os
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = next((parent for parent in HERE.parents if (parent / 'code/llm/structured_trace.py').is_file()), HERE.parents[1])
sys.path.insert(0, str(ROOT / 'code'))
os.environ.setdefault('API_BASE_URL', os.getenv('OPENAI_BASE_URL', 'https://api.openai.com/v1'))
if os.getenv('OPENAI_API_KEY'):
    os.environ.setdefault('API_KEY', os.environ['OPENAI_API_KEY'])
from llm import infer_api_mutation as pipeline
from llm.structured_trace import normalize_wire_output

TASK = 'T2_measurement_free_multi_mutant_ranking'
PDBS = ('1F0M', '2K5N', '2M0X', '1CSQ', '1O6X', '1QKH', '1UFM', '2JN4', '2KXD', '2LSS')
IDS = {p: f'MEGASCALE_processed_dataset2_3_{p}.pdb_protein_stability' for p in PDBS}


def prepare(data_root, pdb, template=None):
    args = argparse.Namespace(task_id='2', input_dir=data_root / TASK / 'norm_data',
        output_root=HERE / 'runs', model='gpt-5-mini', force=True, max_files=None,
        assay_id=[IDS[pdb]], prompt_file=HERE / 'prompt_template.txt')
    tasks = pipeline.discover_tasks(args)
    if len(tasks) != 1:
        raise ValueError(f'Expected exactly one selected assay: {IDS[pdb]}')
    task = tasks[0]
    if task.context.readout_subclass != 'folding_free_energy_stability_readout':
        raise ValueError('Only folding free-energy stability assays are selected')
    if len(task.mutants) != 100 or len(set(task.mutants)) != 100:
        raise ValueError('Expected 100 distinct candidates')
    import re
    seq = task.context.wildtype_sequence
    if len(seq) != task.context.sequence_length:
        raise ValueError('Sequence length mismatch')
    for candidate in task.mutants:
        positions = set()
        parts = candidate.split('+')
        if len(parts) < 2:
            raise ValueError('Expected multi-mutant candidates')
        for part in parts:
            m = re.fullmatch(r'([ACDEFGHIKLMNPQRSTVWY])(\d+)([ACDEFGHIKLMNPQRSTVWY])', part)
            if not m:
                raise ValueError(f'Invalid substitution: {part}')
            wt, pos, mutant = m[1], int(m[2]), m[3]
            if not 1 <= pos <= len(seq) or seq[pos-1] != wt or wt == mutant or pos in positions:
                raise ValueError(f'Sequence/mutation mismatch: {candidate}')
            positions.add(pos)
    return task.context.assay_id, list(task.mutants), pipeline.build_prompt(task, args), task.input_path


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--mode', choices=('smoke', 'all'), default='smoke')
    p.add_argument('--query', choices=PDBS)
    p.add_argument('--dry-run', action='store_true')
    p.add_argument('--data-root', type=Path, default=ROOT / 'PFArena')
    p.add_argument('--output-root', type=Path, default=HERE / 'runs')
    p.add_argument('--model', default='gpt-5-mini')
    p.add_argument('--reasoning-effort', choices=('minimal', 'low', 'medium', 'high'), default=None)
    p.add_argument('--max-output-tokens', type=int, default=32768)
    p.add_argument('--timeout', type=float, default=900)
    args = p.parse_args(argv)
    if args.mode == 'all' and args.query:
        p.error('--query is only valid in smoke mode')
    selected = PDBS if args.mode == 'all' else (args.query or '1F0M',)
    for pdb in selected:
        prepare(args.data_root, pdb)
    if not args.dry_run and not (os.getenv('OPENAI_API_KEY') or os.getenv('API_KEY')):
        p.error('Set OPENAI_API_KEY or API_KEY before a live run')
    timestamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S_%fZ')
    output = args.output_root / f'{args.mode}_{timestamp}'
    output.mkdir(parents=True, exist_ok=False)
    (output / 'prompt_template.txt').write_text((HERE / 'prompt_template.txt').read_text(encoding='utf-8-sig'), encoding='utf-8')
    cli = ['--task-id', '2', '--model', args.model,
        '--input-dir', str(args.data_root / TASK / 'norm_data'), '--output-root', str(output),
        '--prompt-file', str(HERE / 'prompt_template.txt'), '--capture-trace', '--structured-explanations',
        '--num-workers', '1', '--retry-runs', '1', '--api-max-retries', '0',
        '--max-completion-tokens', str(args.max_output_tokens), '--api-timeout', str(args.timeout)]
    if args.reasoning_effort:
        cli += ['--reasoning-effort', args.reasoning_effort]
    for pdb in selected:
        cli += ['--assay-id', IDS[pdb]]
    if args.dry_run:
        cli += ['--dry-run']
    previous = sys.argv
    try:
        sys.argv = [str(ROOT / 'code/llm/infer_api_mutation.py'), *cli]
        return pipeline.main()
    finally:
        sys.argv = previous
        print(f'Artifacts: {output}')


if __name__ == '__main__':
    raise SystemExit(main())
