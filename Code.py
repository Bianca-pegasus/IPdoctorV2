#-----bibliothikes------
import time  #eisagwgi bibliothikis xronou gia ti diaxeirish kathisterisewn
import speedtest #bibliothiki gia metrisi taxytitwn (upload/download) kai ISP
from ping3 import ping #eisagwgi sinartisis ping gia metrisi latency kai loss


#orismos tis basikis synartisis poy ektelei  tis metriseis tou speedtest
def get_network_metrics():
    print(" Εκκίνηση ελέγχου δικτύου...Παρακαλώ περιμένετε...")
    print("-" * 50)  #ektiposi grafikou -*50

# -------------Εύρεση ISP και Speedtest (Download/Upload)---------------
# xrisi try gia diaxeirisi tyxon sfalmatwn
    try:
        print(" Σύνδεση με τον πλησιέστερο server για Speedtest...")
        st = speedtest.Speedtest() #arxikopoihsh kai dhmioyrgia antikeimenou Speedtest
        st.get_best_server() #automati euresi pio kontinou server

# ***Ανάκτηση πληροφοριών ISP***
        config = st.config #lipsi genikon ruthmisewn kai stoixeion xristi apo to speedtest
        isp = config['client']['isp'] #apomonosi kai apothikeusi onomatos ISP
        ip = config['client']['ip'] #apomonosi kai apothikeusi IP
        country = config['client']['country'] #xora pou anikei h IP

        print(f" Πάροχος (ISP): {isp} ({ip}) - {country}", ) #ektiponei IP -xora tis IP
#*****metisi download*****
        print(" Μέτρηση ταχύτητας Download...") #enimeronei me minima ton xristi oti ksekinaei to test
        download_speed = st.download() / 1_000_000  # metatropi bits se  Mbps

#******* metrisi Upload****
        print(" Μέτρηση ταχύτητας Upload...")
        upload_speed = st.upload() / 1_000_000  #  metatropi bits se  Mbps
# ***** opoiadipote ekseresi /sfalma prokipsei*******
    except Exception as e:
        print(f" Σφάλμα κατά το Speedtest/ISP lookup: {e}") #ektiposi sfalmatos
        download_speed, upload_speed, isp = None, None, "Άγνωστος" #times gia na min kolisei

# ******  Latency, Jitter kai Packet Loss ***
#  xrisimopoieite ena stathero  DNS server  gia na einai aksiopisto
    target_host = "8.8.8.8" # google DNS server
    num_pings = 10 # arithmos paketon pou stelnoume
    pings = [] #keni lista gia na mpoun oi times tou ping
    lost_packets = 0 #arxikopoihsh tou metriti xamenon paketon =0

    print(f"Μέτρηση Latency, Jitter και Packet Loss (Αποστολή {num_pings} pings στο {target_host})...")
 # gia na gemisei sosta to  ping mpainei se loupa 10 fores
    for i in range(num_pings):
        try: # gia na apofigoume lathi sto ping
# to ping metatrepei deyterolepta, ta kanoume ms
            response_time = ping(target_host, timeout=2) #apostoli paketou ping me timeout-xrono anamonis =2 lepta
            if response_time is None or response_time is False: #periptwsi lathous
                lost_packets += 1 #lost packets +1
            else: #an to paketo einai ok
                pings.append(response_time * 1000) #metatropi xronou apantisis se ms kai kataxorisi se lista
        except Exception: #tyxon lathis opos adeies kai firewalls
            lost_packets += 1
        time.sleep(0.2)  # mikri pausi sta pings gia na min uperfortwthei h grammi

# -------------ypologismoi ----------
    if pings: #elegxos an yparxei estw kai mia epityxhmeni metrisi
        latency = sum(pings) / len(pings)  # mesos oros latency

        # ypologismos Jitter --mesi diafora anamesa apo diadoxika pings
        jitter_diffs = [abs(pings[i] - pings[i - 1]) for i in range(1, len(pings))] #diafora metaksi diadoxikwn metrisewn
        jitter = sum(jitter_diffs) / len(jitter_diffs) if jitter_diffs else 0 #meso diaforon
    else: #an den exei oute mia epityximeni metrisi
        latency, jitter = None, None
#-------------packet loss--------------------------------------
    packet_loss = (lost_packets / num_pings) * 100 #pososto %xamenon paketon

#----------------emfanisi apotelesmaton----------------------
    print(  "=" * 20 + " ΑΠΟΤΕΛΕΣΜΑΤΑ " + "=" * 20)
    print(f"Πάροχος Internet (ISP) : {isp}")

    if download_speed:
        print(f" Ταχύτητα Download      : {download_speed:.2f} Mbps")#2 dekadika psifia
        print(f"Ταχύτητα Upload        : {upload_speed:.2f} Mbps")

    if latency is not None:
        print(f"  Latency (Ping)        : {latency:.2f} ms")
        print(f" Jitter                 : {jitter:.2f} ms")
    else:
        print("  Latency / Jitter       : Αδυναμία μέτρησης (Timeouts)")

    print(f" Packet Loss            : {packet_loss:.1f}%")
    print("=" * 54)

if __name__ == "__main__": #elegxos an to script trexei apo ton idio xristi
    get_network_metrics() #klisi tis basikis sinartisis
