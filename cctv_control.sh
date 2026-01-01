#!/bin/bash

# A simple manager for the Hikvision Uploader Service
ACTION=$1

case $ACTION in
    start)
        echo "Starting CCTV Uploader..."
        sudo systemctl start cctv
        ;;
    stop)
        echo "Stopping CCTV Uploader..."
        sudo systemctl stop cctv
        ;;
    restart)
        echo "Restarting CCTV Uploader..."
        sudo systemctl restart cctv
        ;;
    status)
        sudo systemctl status cctv
        ;;
    logs)
        echo "Showing live logs (Press Ctrl+C to exit logs)..."
        journalctl -u cctv.service -f
        ;;
    *)
        echo "Usage: ./cctv.sh {start|stop|restart|status|logs}"
        ;;
esac


# ./cctv.sh start
# ./cctv.sh stop
# ./cctv.sh restart
# ./cctv.sh logs: