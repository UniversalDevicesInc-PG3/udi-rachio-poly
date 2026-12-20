## Configuration
* REQUIRED: Key:'api_key' Value: See [Rachio API Key](https://rachio.readme.io/reference/authentication) for instructions on how to obtain Rachio API Key.
* OPTIONAL: Key:'nodeAdditionInterval' Value: On discovery, nodes will be added at this interval (in seconds).

* Make sure to [Configure Webooks](https://github.com/UniversalDevicesInc/udi_python_interface/blob/master/Webhooks.md) on that page, which is also described below:
  * This feature is only available on eisy and polisy using PG3x.
  * PG3 remote access must be configured and active. To configure this, login to [My ISY](https://my.isy.io), and under your ISY, use: Select tools | PG3 | Remote Connection
  * Make sure Remote access is active.
  * The plugin registers with the portal for webhooks on every startup. If events never arrive, confirm remote access is active and the plugin log contains `Webhook start`.
  * If events are not sent to your nodeserver, make sure you are running the latest version, and proceed with a reconfiguration of remote access.
  * Please note that configuring remote access will reboot your eisy/polisy.

Any Rachio units associated with the specified API key should now show up in the ISY, hit "Query" if the status fields are empty.

On a controller with zones 10–16, a schedule can no longer take that zone's node. After upgrading, restart the node server or run Discover. The missing zone is added, and the schedule that had been using that address is added as a new node. Update programs that used the old schedule node.  

Additional notes available on the [github page](https://github.com/UniversalDevicesInc-PG3/udi-rachio-poly/blob/master/README.md)
