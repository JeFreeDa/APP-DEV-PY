from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# MySQL 연결 정보
app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:mysql@localhost/python200_db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class ClrHistory(db.Model):
    __tablename__ = "clr_history"

    id = db.Column(db.Integer, primary_key=True)
    year = db.Column(db.Integer, nullable=False)
    month = db.Column(db.Integer, nullable=False)
    age_20_40_population = db.Column(db.Integer, nullable=False)
    total_population = db.Column(db.Integer, nullable=False)
    clr_value = db.Column(db.Numeric(10, 4), nullable=False)
    created_at = db.Column(db.DateTime, server_default=db.func.now())


with app.app_context():
    # 기존 데이터 전체 삭제
    ClrHistory.query.delete()
    db.session.commit()

    dummy_rows = [
        ClrHistory(year=2022, month=1, age_20_40_population=21500000, total_population=52000000, clr_value=0.4135),
        ClrHistory(year=2022, month=2, age_20_40_population=21480000, total_population=51980000, clr_value=0.4134),
        ClrHistory(year=2022, month=3, age_20_40_population=21450000, total_population=51950000, clr_value=0.4129),
        ClrHistory(year=2022, month=4, age_20_40_population=21420000, total_population=51920000, clr_value=0.4124),
        ClrHistory(year=2022, month=5, age_20_40_population=21400000, total_population=51900000, clr_value=0.4120),
        ClrHistory(year=2022, month=6, age_20_40_population=21380000, total_population=51880000, clr_value=0.4119),
        ClrHistory(year=2022, month=7, age_20_40_population=21350000, total_population=51850000, clr_value=0.4116),
        ClrHistory(year=2022, month=8, age_20_40_population=21320000, total_population=51820000, clr_value=0.4113),
        ClrHistory(year=2022, month=9, age_20_40_population=21300000, total_population=51800000, clr_value=0.4112),
        ClrHistory(year=2022, month=10, age_20_40_population=21280000, total_population=51780000, clr_value=0.4110),
        ClrHistory(year=2022, month=11, age_20_40_population=21250000, total_population=51750000, clr_value=0.4107),
        ClrHistory(year=2022, month=12, age_20_40_population=21220000, total_population=51720000, clr_value=0.4103),

        ClrHistory(year=2023, month=1, age_20_40_population=21200000, total_population=51700000, clr_value=0.4102),
        ClrHistory(year=2023, month=2, age_20_40_population=21180000, total_population=51680000, clr_value=0.4099),
        ClrHistory(year=2023, month=3, age_20_40_population=21150000, total_population=51650000, clr_value=0.4096),
        ClrHistory(year=2023, month=4, age_20_40_population=21120000, total_population=51620000, clr_value=0.4093),
        ClrHistory(year=2023, month=5, age_20_40_population=21100000, total_population=51600000, clr_value=0.4090),
        ClrHistory(year=2023, month=6, age_20_40_population=21080000, total_population=51580000, clr_value=0.4087),
        ClrHistory(year=2023, month=7, age_20_40_population=21050000, total_population=51550000, clr_value=0.4083),
        ClrHistory(year=2023, month=8, age_20_40_population=21020000, total_population=51520000, clr_value=0.4080),
        ClrHistory(year=2023, month=9, age_20_40_population=21000000, total_population=51500000, clr_value=0.4078),
        ClrHistory(year=2023, month=10, age_20_40_population=20980000, total_population=51480000, clr_value=0.4076),
        ClrHistory(year=2023, month=11, age_20_40_population=20950000, total_population=51450000, clr_value=0.4072),
        ClrHistory(year=2023, month=12, age_20_40_population=20920000, total_population=51420000, clr_value=0.4068),

        ClrHistory(year=2024, month=1, age_20_40_population=20900000, total_population=51400000, clr_value=0.4066),
        ClrHistory(year=2024, month=2, age_20_40_population=20880000, total_population=51380000, clr_value=0.4063),
        ClrHistory(year=2024, month=3, age_20_40_population=20850000, total_population=51350000, clr_value=0.4060),
        ClrHistory(year=2024, month=4, age_20_40_population=20820000, total_population=51320000, clr_value=0.4057),
        ClrHistory(year=2024, month=5, age_20_40_population=20800000, total_population=51300000, clr_value=0.4054),
        ClrHistory(year=2024, month=6, age_20_40_population=20780000, total_population=51280000, clr_value=0.4051),
        ClrHistory(year=2024, month=7, age_20_40_population=20750000, total_population=51250000, clr_value=0.4048),
        ClrHistory(year=2024, month=8, age_20_40_population=20720000, total_population=51220000, clr_value=0.4045),
        ClrHistory(year=2024, month=9, age_20_40_population=20700000, total_population=51200000, clr_value=0.4043),
        ClrHistory(year=2024, month=10, age_20_40_population=20680000, total_population=51180000, clr_value=0.4041),
        ClrHistory(year=2024, month=11, age_20_40_population=20650000, total_population=51150000, clr_value=0.4038),
        ClrHistory(year=2024, month=12, age_20_40_population=20620000, total_population=51120000, clr_value=0.4034),

        ClrHistory(year=2025, month=1, age_20_40_population=20600000, total_population=51100000, clr_value=0.4032),
        ClrHistory(year=2025, month=2, age_20_40_population=20580000, total_population=51080000, clr_value=0.4030),
        ClrHistory(year=2025, month=3, age_20_40_population=20550000, total_population=51050000, clr_value=0.4026),
        ClrHistory(year=2025, month=4, age_20_40_population=20520000, total_population=51020000, clr_value=0.4023),
        ClrHistory(year=2025, month=5, age_20_40_population=20500000, total_population=51000000, clr_value=0.4020),
        ClrHistory(year=2025, month=6, age_20_40_population=20480000, total_population=50980000, clr_value=0.4018),
        ClrHistory(year=2025, month=7, age_20_40_population=20450000, total_population=50950000, clr_value=0.4014),
        ClrHistory(year=2025, month=8, age_20_40_population=20420000, total_population=50920000, clr_value=0.4011),
        ClrHistory(year=2025, month=9, age_20_40_population=20400000, total_population=50900000, clr_value=0.4009),
        ClrHistory(year=2025, month=10, age_20_40_population=20380000, total_population=50880000, clr_value=0.4007),
        ClrHistory(year=2025, month=11, age_20_40_population=20350000, total_population=50850000, clr_value=0.4003),
        ClrHistory(year=2025, month=12, age_20_40_population=20320000, total_population=50820000, clr_value=0.3999),

        ClrHistory(year=2026, month=1, age_20_40_population=20300000, total_population=50800000, clr_value=0.3996),
        ClrHistory(year=2026, month=2, age_20_40_population=20280000, total_population=50780000, clr_value=0.3994),
        ClrHistory(year=2026, month=3, age_20_40_population=20250000, total_population=50750000, clr_value=0.3990),
    ]

    db.session.add_all(dummy_rows)
    db.session.commit()

    print("clr_history 기존 데이터 삭제 완료")
    print("clr_history 더미 데이터 INSERT 완료")
    print(f"저장 건수: {len(dummy_rows)}")