''' 
created the venv for python.

> python3 -m venv "name of env"
> source "name of env"/bin/activate

then you can create your script anywhere just make sure your env is activated.
to run the script:
> python3 file.py

'''


from netmiko import ConnectHandler #importing connectHandler class from netmiko library

device = {            # device parameter
    'device_type' : 'linux',
    'host' : '192.168.1.42',
    'username' : 'ayush',
    'password' : 'Ayush9496@'
}

net_connect = ConnectHandler(**device)  # connecting to device using device parameter

output = net_connect.send_command('hostname') # send_command used to run command
print("Hostname: ",output)  # printing the output

output = net_connect.send_command('ip a')
print("ip info: ",output)

output = net_connect.send_command('ip link show up')
print("active interfaces: ", output)

output = net_connect.send_command('ping -c 3 google.com')
print("result is: ", output)

output = net_connect.send_command('ss -tuln')
print('active listening ports: ', output)

net_connect.disconnect()  # clossed the ssh session.

