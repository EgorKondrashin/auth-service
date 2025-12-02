from faststream import FastStream

from src.fast_stream import broker

app = FastStream(
    broker,
)
