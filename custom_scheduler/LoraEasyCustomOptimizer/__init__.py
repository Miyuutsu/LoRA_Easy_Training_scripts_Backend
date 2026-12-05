from typing import Dict, List

from adv_optm.optim import (
    AdaMuon_adv,
    AdamW_adv,
    Adopt_adv,
    Lion_adv,
    Muon_adv,
    Prodigy_adv,
    SignSGD_adv,
    SinkSGD_adv,
)

from LoraEasyCustomOptimizer.adopt import ADOPT
from LoraEasyCustomOptimizer.bilatmuon import BilatMuon
from LoraEasyCustomOptimizer.bilatmuonns import BilatMuonNS
from LoraEasyCustomOptimizer.came import CAME
from LoraEasyCustomOptimizer.compass import Compass
from LoraEasyCustomOptimizer.scion import SCION
from LoraEasyCustomOptimizer.utils import OPTIMIZER

OPTIMIZER_LIST: List[OPTIMIZER] = [
    ADOPT,
    AdaMuon_adv,
    AdamW_adv,
    Adopt_adv,
    BilatMuon,
    BilatMuonNS,
    CAME,
    Compass,
    Lion_adv,
    Muon_adv,
    Prodigy_adv,
    SCION,
    SignSGD_adv,
    SinkSGD_adv,
]

OPTIMIZERS: Dict[str, OPTIMIZER] = {
    optimizer.__name__.lower(): optimizer for optimizer in OPTIMIZER_LIST
}
