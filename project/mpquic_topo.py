import time
from mininet.net import Mininet
from mininet.node import Controller
from mininet.link import TCLink
from mininet.cli import CLI
from mininet.log import setLogLevel

def mpquic_topo():
    setLogLevel('info')
    
    net = Mininet(controller=Controller, link=TCLink)
    net.addController('c0')

    print("*** Thêm các node: Client (h1) và Server (h2)")
    h1 = net.addHost('h1', ip='192.168.1.1/24')
    h2 = net.addHost('h2', ip='192.168.1.2/24')

    print("*** Thêm các Switch đại diện cho 2 đường truyền")
    s1 = net.addSwitch('s1') 
    s2 = net.addSwitch('s2') 

    print("*** Thiết lập cấu hình mạng: 10 Mbps, 44ms RTT")
    net.addLink(h1, s1, intfName1='h1-eth0', params1={'ip': '192.168.1.1/24'}, bw=10, delay='22ms')
    net.addLink(h2, s1, intfName1='h2-eth0', params1={'ip': '192.168.1.2/24'}, bw=10, delay='22ms')

    net.addLink(h1, s2, intfName1='h1-eth1', params1={'ip': '192.168.2.1/24'}, bw=10, delay='22ms')
    net.addLink(h2, s2, intfName1='h2-eth1', params1={'ip': '192.168.2.2/24'}, bw=10, delay='22ms')

    print("*** Bắt đầu mô phỏng mạng")
    net.start()

    print("*** Tự động tắt Checksum Offloading (Sửa lỗi Timeout UDP)")
    for h in [h1, h2]:
        for intf in h.intfList():
            if intf.name != 'lo':
                h.cmd('ethtool -K %s tx off rx off' % intf.name)

    print("\n*** Đang khởi động QUIC Server ngầm...")
    h2.cmd('env TESTCASE=http3 ./quic_server &')
    time.sleep(2)

    print("\n" + "="*65)
    print(" BẢNG KẾT QUẢ ĐO LƯỜNG THỜI GIAN TẢI FILE (1 ĐƯỜNG TRUYỀN) ")
    print("="*65)
    
    files = ['file_1kb.bin', 'file_10kb.bin', 'file_100kb.bin', 'file_1mb.bin', 'file_10mb.bin']
    
    for f in files:
        # ĐÃ THÊM CỜ -q ĐỂ CHẶN IN DỮ LIỆU NHỊ PHÂN
        cmd = f'./quic_client_example -q -insecure https://192.168.1.2:443/{f}'
        
        start_time = time.time()
        h1.cmd(cmd)
        end_time = time.time()
        
        duration = end_time - start_time
        print(f"| Tải {f:<15} | Hoàn thành trong: {duration:>7.3f} giây |")
        
    print("="*65 + "\n")

    print("*** Mở giao diện dòng lệnh của Mininet (CLI)...")
    CLI(net)

    print("*** Dừng mô phỏng")
    net.stop()

if __name__ == '__main__':
    mpquic_topo()
