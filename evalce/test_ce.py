import json
import torch
from metrics_clinical import CheXbertMetrics

test_gts_data = json.load(open("./test_refs.json", 'r'))
test_res_data = json.load(open("./test_result.json", 'r'))
test_res = []
test_gts = []

for key_id in test_gts_data.keys():
    # breakpoint()
    test_gts.extend(test_gts_data[key_id])
    test_res.extend(test_res_data[key_id])

chexbert_metrics = CheXbertMetrics('./chexbert.pth', 16, torch.device('cuda'))

test_ce = chexbert_metrics.compute(test_gts, test_res)

log = dict()
log.update(**{'test_' + k: v for k, v in test_ce.items()})
print(log)

