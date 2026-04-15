import baostock as bs
import json
import sys

def get_stock_data(symbol):
    try:
        # 确定市场代码
        if symbol.startswith('6'):
            bs_symbol = f"sh.{symbol}"
        else:
            bs_symbol = f"sz.{symbol}"
        
        # 登录
        bs.login()
        
        # 查询日线数据
        rs = bs.query_history_k_data_plus(
            bs_symbol,
            "date,open,high,low,close,volume",
            start_date='2026-03-01',
            end_date='2026-03-31',
            frequency="d",
            adjustflag="3"
        )
        
        # 收集数据
        data_list = []
        while (rs.error_code == '0') & rs.next():
            row = rs.get_row_data()
            data_list.append({
                "date": row[0],
                "open": float(row[1]),
                "high": float(row[2]),
                "low": float(row[3]),
                "close": float(row[4]),
                "volume": float(row[5])
            })
        
        bs.logout()
        
        # 返回结果
        if not data_list:
            result = {"error": f"未找到股票 {symbol} 的数据"}
        else:
            latest = data_list[-1]
            result = {
                "symbol": symbol,
                "date": latest['date'],
                "open": latest['open'],
                "high": latest['high'],
                "low": latest['low'],
                "close": latest['close'],
                "volume": latest['volume']
            }
        
        print(json.dumps(result, ensure_ascii=False))
        
    except Exception as e:
        print(json.dumps({"error": str(e)}))

if __name__ == "__main__":
    if len(sys.argv) > 1:
        get_stock_data(sys.argv[1])
    else:
        print(json.dumps({"error": "请提供股票代码，例如：python stock_data.py 600519"}))