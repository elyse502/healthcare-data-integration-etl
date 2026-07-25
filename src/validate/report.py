from src.logging.logger import logger


class ValidationReport:
    @staticmethod
    def log(results: dict) -> None:
        logger.info("Validation Report")
        for rule, count in results.items():
            logger.info("%s: %s", rule, count)