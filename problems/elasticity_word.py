import numpy as np
from econtools.econ.competitive_markets import LinearDemand, LinearSupply, LinearMarket
from econtools.graphs.primitives import Point, Line
from econtools.entities import Good
from econtools.problems.base import GenericProblem, MCQ
from econtools.graphs.axis import Axis
from econtools.math.scaled import Scaled
from itertools import product

class ElasticityWord(GenericProblem):
    default_params = {
        "elasticity": -1,
        "price_change_pct": 0.02
    }
    rpg_topic = "elasticity"
    rpg_title = "6. Elasticity"

    def build(self, rng):
        p = self.params
        pincdec = "increases" if p['price_change_pct'] > 0 else "decreases"
        quantity_change_pct = p['elasticity'] * p['price_change_pct']
        qincdec = "increases" if quantity_change_pct > 0 else "decreases"
        revenue_change_pct = p['price_change_pct'] + quantity_change_pct
        rincdec = "increases" if revenue_change_pct >0 else "decreases"

        # --- setups ---
        setup = f"Suppose a firm faces a demand curve with a price elasticity of ${p['elasticity']:g}$. If the firm {pincdec} its prices by ${np.abs(p['price_change_pct'])*100:g}$\\%:"

        online_setup = f"Suppose a firm faces a demand curve with a price elasticity of \\({p['elasticity']:g}\\). If the firm {pincdec} its prices by \\({np.abs(p['price_change_pct'])*100:g}\\)%:"

        self.add_setup(setup=setup, online_setup=online_setup)

        # --- questions ---
        question = f"Quantity will change by:"
        answer = quantity_change_pct
        self.add_numeric_question(question=question, answer=answer, delta=0.01, rng=rng, numtype='%', must_positive=False)

        question = f"Revenue will change by:"
        answer = revenue_change_pct
        self.add_numeric_question(question=question, answer=answer, delta=0.01, rng=rng, numtype='%', must_positive=False)

    def check_solution(self):
        p = self.params
        if p['elasticity'] >= 0:
            return False
        if p['price_change_pct'] == 0:
            return False
        return True

    @classmethod
    def candidate_params(cls, rng):
        N_SAMPLES = 300
        for i in range(N_SAMPLES):
            elasticity = rng.choice(np.arange(-2, 0, 0.1))
            price_change_pct = rng.choice(np.arange(-0.05, 0.051, 0.001))
            yield {
                'elasticity': elasticity,
                'price_change_pct': price_change_pct
            }


    