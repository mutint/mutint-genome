"""What the Overview panel is handed: the whole experiment on one ring.

The panel sends the mutations and not the calls (`with_calls=False`): the Overview draws
every sample's mutations together, so which sample carries which is a payload it has no use
for. The page is where that is chosen.
"""

from mutint_genome.payload import genome_payload


def genome_panel_context(experiment, request):
    return {"genome_panel": genome_payload(experiment, with_calls=False),
            "experiment_id": experiment.id}
