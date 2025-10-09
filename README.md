# pantry

A simple pantry inventory app that can be self hosted on most laptops with docker and accessible from anywhere on your network.

![pantry](docs/images/pantry.png)

You can add items via their UPC codes (scanned in via a handheld UPC scanner or entered manually) to perform a lookup on the item's name and brand name, and optionally provide a simple expiration date for the product.

![add-by-upc](docs/images/add-by-upc.png)

Your inventory is accessible from throughout your network and can be easily filtered to search and sort for particular items.

If you're unable to identify your item based on its UPC code, you can manually enter the items details using the `Manual Entry` selection.

![manual-entry](docs/images/manual-entry.png)

## Usage

Be sure you have Docker installed on your machine, please refer to their installation instructions for your operating system.

#### Building Locally

We'll need to build the containers - be sure you have docker started and running and are executing the following commands from the root of this repository.

```
make build
```

Once build you can bring the deployment up with

```
docker compose up -d
```

Access the portal at [http://localhost](http://localhost) or via your machine's ip address.

Data is stored in a SQLite database and persisted using a docker volume on your machine. See docker's documentation if you need to move this volume to other storage mediums or to another machine.

To stop the application at any time use

```
docker compose down
```

#### Updates

Update the containers simply by taking the application down, then rebuilding the containers:

```
make update
```