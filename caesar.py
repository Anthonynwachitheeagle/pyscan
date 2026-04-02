import subprocess
print ("enter a domain to scan")
domain = input()
print ("scanning domain, please wait bro lol....")
result = subprocess.run(
  ["nmap", "-sV", "-O", domain],
  capture_output = True,
  text = True,
  )
print (result.stdout)
print (result.stderr)
