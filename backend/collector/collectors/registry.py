from collectors.generic import GenericCollector
from collectors.gad import GADCollector
from collectors.wordpress import WordpressCollector
from collectors.higher import HigherCollector
from collectors.higher import HigherCollector
from collectors.finance import FinanceCollector
COLLECTOR_MAP = {

    "generic": GenericCollector,

    "wordpress": WordpressCollector,

    "gad": GADCollector,

    "higher": HigherCollector,

    "finance": FinanceCollector,
}