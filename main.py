from pathlib import Path

ENTRY = """1. 06:50Z Helius=whale/holder,Jupiter=px/slip,Birdeye=OHLCV/liq,DexScreener=newpair,X=ment
2. 07:00 PG drop liq<$50k,age<2h,top10>60%,mint/freezeOn,LP!locked/burned;missSafe=drop,missSig=0
3. Score vol24>=3x7dmed:30,whaleNetBuy>=$25k:25,+8%&slip<2%:20,ment24+150%vs7dmed:15,liq+20%vs24h:10;act>=70
4. Claude Sonnet pass:thesis/risk/invalid+links;07:15 digest;rescan13/19,drop<50;logT+24h PnL/label,retune cutoffs
5. Telegram+Discord>=70|wNetBuy>=$100k;dedupe tok+sig6h,max12/d,mute23-06 exc>=90
6. Helius<=10,Birdeye<=5,X<=1rps;retry429hdr/5xx3x bkoff;cache15m;stale>30m DATA-GAP;$5/d cap+costlog"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 600, len(ENTRY)
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
