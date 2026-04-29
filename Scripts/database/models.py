from sqlalchemy import BigInteger, ForeignKey, String, Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Master(Base):
    __tablename__ = "masters"

    id: Mapped[int] = mapped_column(primary_key=True)
    tg_id: Mapped[int] = mapped_column(BigInteger, unique=True)
    name: Mapped[str] = mapped_column(String(100))

    # ВОТ ЭТО ПОЛЕ ОШИБКА НЕ НАХОДИТ:
    # Имя переменной (services) должно совпадать с тем, что написано в Service в back_populates
    services: Mapped[list["Service"]] = relationship(
        back_populates="master", cascade="all, delete-orphan"
    )


class Service(Base):
    __tablename__ = "services"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))
    price: Mapped[int] = mapped_column(Integer)
    master_id: Mapped[int] = mapped_column(ForeignKey("masters.id"))

    # Здесь мы говорим: "Ищи поле 'services' в классе Master"
    master: Mapped["Master"] = relationship(back_populates="services")