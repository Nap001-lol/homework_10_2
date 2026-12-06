import logging
import os

import pandas as pd

logger = logging.getLogger(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_CSV = os.path.join(BASE_DIR, "..", "data_df", "transactions.csv")
DEFAULT_XLSX = os.path.join(BASE_DIR, "..", "data_df", "transactions_excel.xlsx")


def df_transactions_csv(file_path: str = DEFAULT_CSV) -> list[dict]:
    try:
        data = pd.read_csv(file_path, sep=";")
        records = data.to_dict(orient="records")
        formatted_records = []

        for row in records:

            from_val = row.get("from")
            if pd.isna(from_val):
                from_val = None

            to_val = row.get("to")
            if pd.isna(to_val):
                to_val = None

            formatted_row = {
                "id": row.get("id"),
                "state": row.get("state"),
                "date": row.get("date"),
                "description": row.get("description"),
                "from": from_val,
                "to": to_val,
                "operationAmount": {
                    "amount": str(row.get("amount")),  # переводим в str как в JSON
                    "currency": {"name": row.get("currency_name"), "code": row.get("currency_code")},
                },
            }
            formatted_records.append(formatted_row)

        logger.info(f"Успешно прочитан CSV: {file_path}. Строк: {len(data)}")
        return formatted_records

    except FileNotFoundError:
        logger.error(f"Файл не найден: {file_path}")
        return []
    except Exception as e:
        logger.error(f"Ошибка при чтении CSV: {e}")
        return []


def df_transactions_xlsx(file_path: str = DEFAULT_XLSX) -> list[dict]:
    try:
        data = pd.read_excel(file_path)
        logger.info(f"Успешно прочитан excel: {file_path}. Строк: {len(data)}")

        records = data.to_dict(orient="records")
        formatted_records = []

        for row in records:

            from_val = row.get("from")
            if pd.isna(from_val):
                from_val = None

            to_val = row.get("to")
            if pd.isna(to_val):
                to_val = None

            formatted_row = {
                "id": row.get("id"),
                "state": row.get("state"),
                "date": row.get("date"),
                "description": row.get("description"),
                "from": from_val,
                "to": to_val,
                "operationAmount": {
                    "amount": str(row.get("amount")),  # переводим в str как в JSON
                    "currency": {"name": row.get("currency_name"), "code": row.get("currency_code")},
                },
            }
            formatted_records.append(formatted_row)

        logger.info(f"Успешно прочитан excel: {file_path}. Строк: {len(data)}")
        return formatted_records

    except FileNotFoundError:
        logger.error(f"Файл не найден: {file_path}")
        return []
    except Exception as e:
        logger.error(f"Ошибка при чтении excel: {e}")
        return []
