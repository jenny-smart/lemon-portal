"""地區清單與環境變數對應。"""

REGIONS = ["台北", "台中", "桃園", "新竹", "高雄"]

REGION_ENV_PREFIX = {
    "台北": "TAIPEI",
    "台中": "TAICHUNG",
    "桃園": "TAOYUAN",
    "新竹": "HSINCHU",
    "高雄": "KAOHSIUNG",
}


def region_email_env(region: str) -> str:
    prefix = REGION_ENV_PREFIX.get(region)
    if not prefix:
        raise ValueError(f"未知地區: {region}")
    return f"{prefix}_EMAIL"


def region_password_env(region: str) -> str:
    prefix = REGION_ENV_PREFIX.get(region)
    if not prefix:
        raise ValueError(f"未知地區: {region}")
    return f"{prefix}_PASSWORD"
