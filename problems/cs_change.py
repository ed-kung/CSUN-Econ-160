import numpy as np
from econtools.econ.competitive_markets import LinearDemand, LinearSupply, LinearMarket
from econtools.graphs.primitives import Point, Line
from econtools.entities import Good
from econtools.problems.base import GenericProblem
from econtools.graphs.axis import Axis

class CSChange(GenericProblem):
    default_params = {
        # pscale/qscale (price and quantity per grid unit) come from the good
        "good": Good.get("widgets"),
        "equilibrium": (6, 6),
        "new_equilibrium_point": (8, 4),
        "old_supply_point": (0, 0)
    }
    rpg_topic = "consumer-producer-surplus"
    rpg_title = "7. Consumer and Producer Surplus"

    def build(self, rng):
        p = self.params
        equilibrium = Point(x=p['equilibrium'][0], y=p['equilibrium'][1])
        new_equilibrium_point = Point(x=p['new_equilibrium_point'][0], y=p['new_equilibrium_point'][1])
        old_supply_point = Point(x=p['old_supply_point'][0], y=p['old_supply_point'][1])

        demand = LinearDemand.from_points(equilibrium, new_equilibrium_point, label="D", labelstyle="label", labelshift=0.2)
        supply1 = LinearSupply.from_points(equilibrium, old_supply_point, label="S1", labelstyle="label", labelshift=0.2)
        supply2 = LinearSupply.from_point_slope(new_equilibrium_point, slope=supply1.b, label="S2", labelstyle="label", labelshift=0.2, color='red')

        market1 = LinearMarket(demand=demand, supply=supply1)
        market2 = LinearMarket(demand=demand, supply=supply2)

        CS_change = 0.5 * (equilibrium.y - new_equilibrium_point.y) * (new_equilibrium_point.x + equilibrium.x)

        good = p['good']
        axis = Axis(
            xn=13, yn=13, xscale=good.qscale, yscale=good.pscale, xlab="Quantity", ylab="Price",
            xnumtype='', ynumtype='$', xrot=45, yrot=0 
        )
        axis.add(demand, supply1, supply2)
        self.add_axis("graph", axis)   # saved as <name>_graph.png by draw_graphs()
        self.demand = demand
        self.supply1 = supply1
        self.supply2 = supply2
        self.market1 = market1
        self.market2 = market2
        self.axis = axis
        self.pscale = good.pscale
        self.qscale = good.qscale
        self.sol = {
            'CS_change': CS_change
        }

        # --- setups ---
        setup = f"Supply and demand in the perfectly competitive market for {p['good'].market} is shown in the diagram below."
        setup += "\n\n" + self.latex_image("graph")
        setup += f"\n\nOne day, the supply curve changes from S1 to S2."

        online_setup = f"<p>Supply and demand in the perfectly competitive market for {p['good'].market} is shown in the diagram below.</p>"
        online_setup += self.online_image("graph")
        online_setup += f"<p>One day, the supply curve changes from S1 to S2.</p>"

        self.add_setup(setup=setup, online_setup=online_setup)

        # --- questions ---
        q = "Calculate the change in consumer surplus as supply moves from S1 to S2."
        self.add_numeric_question(q, answer=CS_change, rng=rng, scale=self.pscale*self.qscale, numtype='$')

    def check_solution(self):
        if self.demand.a <= self.supply1.a:
            return False
        if self.demand.a <= self.supply2.a:
            return False
        if self.demand.a > 12:
            return False
        if self.supply1.a < 0:
            return False
        if self.supply2.a < 0:
            return False
        return True
    
    @classmethod
    def candidate_params(cls, rng):
        N_SAMPLES = 500
        for i in range(N_SAMPLES):
            good = Good.sample(rng, tags='market')   # graph scales: good.pscale/qscale per grid unit
            good.qscale = rng.choice([100, 500, 1_000, 5_000, 10_000, 50_000, 100_000, 1_000_000])
            eq_x = rng.integers(4, 9)
            eq_y = rng.integers(4, 8)
            old_supply_point = (0, rng.integers(0, eq_y-1))
            flip = rng.integers(0, 2)
            if flip == 0:
                new_equilibrium_point = (rng.integers(2, eq_x), rng.integers(eq_y+1, 11))
            else:
                new_equilibrium_point = (rng.integers(eq_x+1, 11), rng.integers(old_supply_point[1]+1, eq_y))

            equilibrium = (eq_x, eq_y)

            yield {
                'good': good,
                'equilibrium': equilibrium,
                'new_equilibrium_point': new_equilibrium_point,
                'old_supply_point': old_supply_point
            }