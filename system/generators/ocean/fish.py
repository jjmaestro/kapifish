import logging

from kapitan.inputs.kadet import load_from_search_paths

logger = logging.getLogger(__name__)

kgenlib = load_from_search_paths("kgenlib")

logger.debug(">>> system/generators/ocean/fish")


@kgenlib.register_generator(
    path="generators.ocean.fish",
)
class FishGenerator(kgenlib.BaseContent):
    def body(self):
        logger.debug(">>> FishGenerator body()")
        self.root.spec.family = self.config.get("family", None)
