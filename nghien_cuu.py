import json

from danh_muc import category_report


THANG_7_JSON = """
{
  "name": "Tháng 7",
  "items": [
    {
      "name": "Ăn uống",
      "items": [
        150000,
        {
          "name": "Cà phê",
          "items": [45000, 30000, -15000]
        }
      ]
    },
    {
      "name": "Di chuyển",
      "items": [
        {
          "name": "Xe ôm",
          "items": [30000, 45000]
        },
        {
          "name": "Xăng",
          "items": [120000]
        }
      ]
    },
    {
      "name": "Hóa đơn",
      "items": [250000, 180000]
    },
    {
      "name": "Giải trí",
      "items": []
    }
  ]
}
"""


def json_to_category(data):
    return (
        data["name"],
        [
            json_to_category(item) if isinstance(item, dict) else item
            for item in data["items"]
        ],
    )


if __name__ == "__main__":
    data = json.loads(THANG_7_JSON)
    category = json_to_category(data)
    print(category_report(category))
