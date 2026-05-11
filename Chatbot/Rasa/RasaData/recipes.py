"""
Custom Rasa Recipe để register Database Training Component
"""
from rasa.engine.recipes.default_recipe import DefaultV1Recipe
from components.database_training_component import DatabaseTrainingComponent


@DefaultV1Recipe.register(
    DefaultV1Recipe.ComponentType.MESSAGE_FEATURIZER,
    is_trainable=False,
    is_finetuneable=False,
    model_from=None,
    model_to=None,
)
class DatabaseTrainingComponentRecipe(DefaultV1Recipe):
    """Recipe để register DatabaseTrainingComponent"""
    
    @classmethod
    def name(cls) -> str:
        return "DatabaseTrainingComponent"
    
    @classmethod
    def required_packages(cls) -> list[str]:
        return ["mysql-connector-python", "PyYAML"]
    
    @classmethod
    def create(
        cls,
        config: dict,
        model_storage,
        resource,
        execution_context,
    ) -> DatabaseTrainingComponent:
        return DatabaseTrainingComponent.create(config)


