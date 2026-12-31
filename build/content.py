"""Hand-maintained Tennessee content used by the generator: regions, time zones, utilities, transit,
state-wide links and facts, and extra detail for the larger towns.

Keep facts here evergreen (no years in titles) and only add a figure when it has a source.
Links are checked by build/check_links.py (run in GitHub Actions)."""

# ---------------------------------------------------------------- regions
# Nine regions that follow Tennessee's nine development districts (whole counties), with plain-language
# names. County lists: Tennessee Comptroller of the Treasury development district directory, plus the
# MidSouth (Memphis area) district. Order = display order, east to west.
REGIONS = {
    'Northeast Tennessee & the Tri-Cities': {
        'slug': 'northeast-tennessee-tri-cities',
        'counties': ['Carter', 'Greene', 'Hancock', 'Hawkins', 'Johnson', 'Sullivan', 'Unicoi', 'Washington'],
        'desc': ('The state\'s northeastern corner is mountain country along the Virginia and North Carolina lines. The Tri-Cities of '
                 'Johnson City, Kingsport and Bristol hold most of its people, and Jonesborough, the oldest town in Tennessee, sits between them. '
                 'Small towns such as Elizabethton, Erwin, Greeneville, Rogersville and Mountain City fill the valleys, with Roan Mountain and the '
                 'Appalachian Trail on the ridges above.'),
        'living': 'Health care, East Tennessee State University, Eastman Chemical in Kingsport and manufacturing, four seasons and some of the lowest housing costs in the eastern half of the state.',
        'visit': 'Bristol\'s Birthplace of Country Music Museum and speedway, historic Jonesborough, Roan Mountain\'s rhododendron gardens and Watauga Lake.',
    },
    'Knoxville & the Smokies': {
        'slug': 'knoxville-smokies',
        'counties': ['Anderson', 'Blount', 'Campbell', 'Claiborne', 'Cocke', 'Grainger', 'Hamblen', 'Jefferson', 'Knox', 'Loudon',
                     'Monroe', 'Morgan', 'Roane', 'Scott', 'Sevier', 'Union'],
        'desc': ('Knoxville, home of the University of Tennessee, anchors the upper Tennessee Valley. To the south, Maryville and the Sevier County '
                 'towns of Sevierville, Pigeon Forge and Gatlinburg lead into Great Smoky Mountains National Park. Oak Ridge, built for the '
                 'Manhattan Project, lies to the west, and the Cumberland Plateau rises on the north side of the region around Big South Fork.'),
        'living': 'Jobs at the university, Oak Ridge National Laboratory, hospitals and tourism, plenty of lakes on the TVA reservoirs, and a mid-sized metro feel.',
        'visit': 'Great Smoky Mountains National Park, Dollywood, downtown Knoxville\'s Market Square, the Museum of Appalachia and Norris and Douglas lakes.',
    },
    'Chattanooga & Southeast Tennessee': {
        'slug': 'chattanooga-southeast-tennessee',
        'counties': ['Bledsoe', 'Bradley', 'Grundy', 'Hamilton', 'Marion', 'McMinn', 'Meigs', 'Polk', 'Rhea', 'Sequatchie'],
        'desc': ('Chattanooga sits where the Tennessee River cuts through the ridges at the Georgia line, with Lookout Mountain and Signal Mountain '
                 'above it. Cleveland and Athens lie up the valley toward Knoxville, the Sequatchie Valley runs north between plateau walls, and '
                 'the Ocoee River and Cherokee National Forest cover Polk County. Part of the region keeps Central Time.'),
        'living': 'A riverfront city with outdoor recreation at its door, jobs in insurance, health care and manufacturing, and lower costs than Nashville.',
        'visit': 'The Tennessee Aquarium, Lookout Mountain, Ruby Falls, whitewater on the Ocoee and the trails and waterfalls of Fiery Gizzard and Savage Gulf state parks.',
    },
    'Upper Cumberland': {
        'slug': 'upper-cumberland',
        'counties': ['Cannon', 'Clay', 'Cumberland', 'DeKalb', 'Fentress', 'Jackson', 'Macon', 'Overton', 'Pickett', 'Putnam', 'Smith',
                     'Van Buren', 'Warren', 'White'],
        'desc': ('Between Nashville and Knoxville, the Upper Cumberland spreads across the Highland Rim and the Cumberland Plateau. Cookeville, '
                 'home of Tennessee Tech, is the regional hub, with Crossville, McMinnville, Sparta, Smithville and Livingston around it. '
                 'Center Hill, Dale Hollow and Cordell Hull lakes and dozens of waterfalls make it a quiet outdoor region.'),
        'living': 'Small-town living, low housing costs, plateau retirement communities around Crossville, and an easy drive to Interstate 40.',
        'visit': 'Fall Creek Falls, Burgess Falls, Cummins Falls, Rock Island State Park and the houseboat lakes of Dale Hollow and Center Hill.',
    },
    'Greater Nashville': {
        'slug': 'greater-nashville',
        'counties': ['Cheatham', 'Davidson', 'Dickson', 'Houston', 'Humphreys', 'Montgomery', 'Robertson', 'Rutherford', 'Stewart',
                     'Sumner', 'Trousdale', 'Williamson', 'Wilson'],
        'desc': ('Nashville, the state capital, and its suburbs make up Tennessee\'s largest and fastest-growing metro. Franklin, Brentwood and Spring Hill '
                 'grow to the south, Murfreesboro and Smyrna to the southeast, Hendersonville and Gallatin along Old Hickory Lake, and Mount Juliet and '
                 'Lebanon to the east. Clarksville, next to Fort Campbell, is the region\'s second city, and rural counties stretch west to Kentucky Lake.'),
        'living': 'The state\'s biggest job market (health care, music and entertainment, state government, logistics and corporate offices), with the highest housing costs in Tennessee.',
        'visit': 'The Grand Ole Opry, Ryman Auditorium, the Country Music Hall of Fame, The Hermitage, historic Franklin and Stones River National Battlefield.',
    },
    'South Central Tennessee': {
        'slug': 'south-central-tennessee',
        'counties': ['Bedford', 'Coffee', 'Franklin', 'Giles', 'Hickman', 'Lawrence', 'Lewis', 'Lincoln', 'Marshall', 'Maury', 'Moore',
                     'Perry', 'Wayne'],
        'desc': ('South of Nashville, rolling farm country runs to the Alabama line. Columbia and the Maury County towns feel the pull of the Nashville '
                 'metro, while Shelbyville, Lewisburg, Tullahoma, Manchester, Winchester, Fayetteville, Pulaski and Lawrenceburg are classic county-seat '
                 'towns. Lynchburg, in tiny Moore County, is the home of Jack Daniel\'s.'),
        'living': 'Manufacturing, Arnold Air Force Base and the Tullahoma aerospace corridor, horse farms, and housing that costs much less than in Williamson County.',
        'visit': 'The Jack Daniel Distillery, the Tennessee Walking Horse National Celebration in Shelbyville, Old Stone Fort and Tims Ford State Park.',
    },
    'Northwest Tennessee': {
        'slug': 'northwest-tennessee',
        'counties': ['Benton', 'Carroll', 'Crockett', 'Dyer', 'Gibson', 'Henry', 'Lake', 'Obion', 'Weakley'],
        'desc': ('Flat, fertile farmland between the Tennessee and Mississippi rivers. Dyersburg, Union City, Martin, Paris, Milan and Humboldt are the '
                 'main towns, the University of Tennessee at Martin is the largest school, and Kentucky Lake forms the eastern edge. Reelfoot Lake, '
                 'created by the New Madrid earthquakes, lies in the far northwest corner.'),
        'living': 'Farming, food processing and manufacturing, short commutes, and among the most affordable homes in the state.',
        'visit': 'Reelfoot Lake\'s cypress swamps and winter bald eagles, Paris Landing on Kentucky Lake and the small Eiffel Tower in Paris.',
    },
    'Jackson & Southwest Tennessee': {
        'slug': 'jackson-southwest-tennessee',
        'counties': ['Chester', 'Decatur', 'Hardeman', 'Hardin', 'Haywood', 'Henderson', 'Madison', 'McNairy'],
        'desc': ('Jackson, halfway between Memphis and Nashville on Interstate 40, is the hub of this mostly rural region. Bolivar, Brownsville, '
                 'Henderson, Lexington, Savannah and Selmer are the county seats around it, and the Tennessee River runs along the eastern side past '
                 'Shiloh National Military Park and Pickwick Lake.'),
        'living': 'Health care, manufacturing and colleges in Jackson, Ford\'s truck plant site (formerly BlueOval City) in Haywood County, and low living costs.',
        'visit': 'Shiloh National Military Park, Pickwick Landing State Park, Casey Jones Village in Jackson and Pinson Mounds.',
    },
    'Memphis & the Mid-South': {
        'slug': 'memphis-mid-south',
        'counties': ['Fayette', 'Lauderdale', 'Shelby', 'Tipton'],
        'desc': ('Memphis, on the bluffs above the Mississippi River, is Tennessee\'s second-largest city and the center of a metro that reaches into '
                 'Mississippi and Arkansas. Bartlett, Collierville, Germantown, Lakeland, Arlington and Millington are its Shelby County suburbs, '
                 'and Covington, Munford, Ripley, Oakland and Somerville are the growing towns beyond.'),
        'living': 'A logistics hub built around FedEx and the river, rail and interstates, major hospitals, and big-city amenities at some of the lowest metro housing costs in the country.',
        'visit': 'Graceland, Beale Street, the National Civil Rights Museum, Sun Studio, Shelby Farms Park and Memphis barbecue.',
    },
}
REGION_OF = {c: r for r, v in REGIONS.items() for c in v['counties']}

# The 30 counties on Eastern Time; the other 65 keep Central Time. Matches the majority time zone of each
# county's places in the Census ZIP data (build/data/place_zips.json) and the count of 30 Eastern counties.
EASTERN = {'Anderson', 'Blount', 'Bradley', 'Campbell', 'Carter', 'Claiborne', 'Cocke', 'Grainger', 'Greene', 'Hamblen',
           'Hamilton', 'Hancock', 'Hawkins', 'Jefferson', 'Johnson', 'Knox', 'Loudon', 'McMinn', 'Meigs', 'Monroe', 'Morgan',
           'Polk', 'Rhea', 'Roane', 'Scott', 'Sevier', 'Sullivan', 'Unicoi', 'Union', 'Washington'}

# Area codes that belong to Tennessee (the ZIP data also lists Kentucky, Georgia and other codes near the borders).
TN_AREA_CODES = ('423', '615', '629', '729', '731', '865', '901', '931')
# Base area code by county, from the area code boundaries in the NANPA planning letters and the
# Tennessee Public Utility Commission's area code notices. 629 overlays 615, and 729 overlays 423
# (new 729 numbers assigned from September 5, 2025), so those pairs always go together.
_AC = {
    '901': 'Shelby Tipton Fayette',
    '731': 'Lake Obion Weakley Henry Dyer Gibson Carroll Benton Lauderdale Crockett Haywood Madison Henderson Decatur Chester Hardeman McNairy Hardin',
    '615': 'Davidson Williamson Rutherford Wilson Sumner Robertson Cheatham Dickson Trousdale Smith Macon DeKalb Cannon',
    '931': 'Montgomery Stewart Houston Humphreys Hickman Perry Lewis Wayne Lawrence Giles Maury Marshall Bedford Lincoln Moore Franklin Coffee Warren Grundy Van_Buren White Putnam Jackson Clay Overton Pickett Fentress Cumberland',
    '865': 'Knox Blount Sevier Loudon Roane Anderson Union Grainger Jefferson',
    '423': 'Hamilton Marion Sequatchie Bledsoe Rhea Meigs Bradley Polk McMinn Monroe Morgan Scott Campbell Claiborne Hancock Hawkins Hamblen Cocke Greene Washington Sullivan Carter Unicoi Johnson',
}
OVERLAY = {'615': '629', '423': '729'}
COUNTY_AREA_CODE = {c.replace('_', ' '): code for code, cs in _AC.items() for c in cs.split()}
# Places that straddle an area code boundary: Spring Hill's main county is Williamson (615 and 629), and its
# Maury County side keeps 931.
PLACE_EXTRA_AREA_CODES = {'Spring Hill': ('931',)}

# ---------------------------------------------------------------- utilities (confirm by address)
# Almost all of Tennessee buys power from TVA through a local power company (a city utility or a cooperative).
TVA_LPC = ('your local TVA power company', 'https://www.tva.com/energy/our-power-system/local-power-companies')
NES = ('Nashville Electric Service', 'https://www.nespower.com/')
MLGW = ('Memphis Light, Gas and Water', 'https://www.mlgw.com/')
MTE = ('Middle Tennessee Electric', 'https://www.mte.com/')
SCES = ('Sevier County Electric System', 'https://sces.net/')
ELECTRIC_PLACE = {
    'Nashville': [NES], 'Memphis': [MLGW], 'Bartlett': [MLGW], 'Germantown': [MLGW], 'Millington': [MLGW],
    'Knoxville': [('Knoxville Utilities Board (KUB)', 'https://www.kub.org/')],
    'Chattanooga': [('EPB', 'https://epb.com/')],
    'Clarksville': [('CDE Lightband', 'https://www.cdelightband.com/')],
    'Murfreesboro': [MTE], 'Smyrna': [MTE], 'La Vergne': [MTE], 'Franklin': [MTE], 'Mount Juliet': [MTE], 'Lebanon': [MTE],
    'Johnson City': [('BrightRidge', 'https://www.brightridge.com/')],
    'Kingsport': [('Kingsport Power (Appalachian Power)', 'https://www.appalachianpower.com/')],
    'Bristol': [('Bristol Tennessee Essential Services', 'https://www.btes.net/')],
    'Jackson': [('Jackson Energy Authority', 'https://www.jaxenergy.com/')],
    'Cleveland': [('Cleveland Utilities', 'https://www.clevelandutilities.com/')],
    'Columbia': [('Columbia Power and Water Systems', 'https://www.cpws.com/')],
    'Cookeville': [('Cookeville Energy Department', 'https://cookeville-tn.gov/')],
    'Greeneville': [('Greeneville Energy Authority', 'https://www.mygea.net/')],
    'Rogersville': [('Holston Electric Cooperative', 'https://www.holstonelectric.com/')],
    'Athens': [('Athens Utilities Board', 'https://www.aub.org/')],
    'Sevierville': [SCES], 'Pigeon Forge': [SCES], 'Gatlinburg': [SCES],
}
GAS_PLACE = {
    'Nashville': ('Piedmont Natural Gas', 'https://www.piedmontng.com/'),
    'Memphis': MLGW, 'Bartlett': MLGW, 'Germantown': MLGW,
    'Knoxville': ('Knoxville Utilities Board (KUB)', 'https://www.kub.org/'),
    'Chattanooga': ('Chattanooga Gas', 'https://www.chattanoogagas.com/'),
    'Jackson': ('Jackson Energy Authority', 'https://www.jaxenergy.com/'),
    'Athens': ('Athens Utilities Board', 'https://www.aub.org/'),
    'Murfreesboro': ('Atmos Energy', 'https://www.atmosenergy.com/'),
    'Franklin': ('Atmos Energy', 'https://www.atmosenergy.com/'),
    'Johnson City': ('Atmos Energy', 'https://www.atmosenergy.com/'),
}

TRANSIT_PLACE = {
    'Nashville': ('WeGo Public Transit', 'https://www.wegotransit.com/'),
    'Memphis': ('MATA (Memphis Area Transit Authority)', 'https://www.matatransit.com/'),
    'Knoxville': ('Knoxville Area Transit (KAT)', 'https://www.katbus.com/'),
    'Chattanooga': ('CARTA', 'https://www.gocarta.org/'),
    'Franklin': ('Franklin Transit Authority', 'https://www.franklintransit.org/'),
}

# ---------------------------------------------------------------- school districts
# Names as people use them, by NCES LEA ID; other systems are named from the NCES record
# ("Hamblen County" becomes "Hamblen County Schools").
DISTRICT_NAME = {
    '4703180': 'Metro Nashville Public Schools',
    '4700148': 'Memphis-Shelby County Schools',
    '4702580': 'Jackson-Madison County Schools',
    '4703030': 'Clarksville-Montgomery County Schools',
    '4701400': 'Gibson County Special School District',
    '4701260': 'Franklin Special School District',
    '4704490': 'West Carroll Special School District',
    '4701890': 'Hollow Rock-Bruceton Special School District',
    '4703900': 'South Carroll Special School District',
    '4703540': 'Richard City Special School District',
    '4702010': 'Huntingdon Special School District',
    '4702370': 'Lebanon Special School District',
    '4700149': 'Collierville Schools',
    '4700151': 'Germantown Municipal School District',
    '4700152': 'Arlington Community Schools',
    '4700153': 'Bartlett City Schools',
    '4700154': 'Lakeland School System',
    '4703240': 'Oak Ridge Schools',
    '4702130': 'Johnson City Schools',
    '4702190': 'Kingsport City Schools',
    '4700360': 'Bristol Tennessee City Schools',
    '4703150': 'Murfreesboro City Schools',
    '4702760': 'Maury County Public Schools',
}

# ---------------------------------------------------------------- statewide links
L = {
    'dl_new': 'https://www.tn.gov/safety/driver-services/classd/dlnew.html',
    'reg_new': 'https://www.tn.gov/revenue/title-and-registration/vehicle-registration/registration-new.html',
    'title_new': 'https://www.tn.gov/revenue/title-and-registration/vehicle-titling/titling-a-vehicle-new.html',
    'register': 'https://ovr.govote.tn.gov/',
    'sos_elections': 'https://sos.tn.gov/elections',
    'jobs4tn': 'https://www.jobs4tn.gov/',
    'labor': 'https://www.tn.gov/workforce.html',
    'dhs': 'https://www.tn.gov/humanservices.html',
    'tenncare': 'https://www.tn.gov/tenncare.html',
    'healthcare_gov': 'https://www.healthcare.gov/',
    'tn211': 'https://www.tn211.org/',
    'thda': 'https://thda.org/',
    'tdoe': 'https://www.tn.gov/education.html',
    'nces': 'https://nces.ed.gov/ccd/schoolsearch/',
    'nces_district': 'https://nces.ed.gov/ccd/districtsearch/district_detail.asp?ID2=',
    'fcc': 'https://broadbandmap.fcc.gov/',
    'smartway': 'https://smartway.tn.gov/',
    'airnow': 'https://www.airnow.gov/',
    'travel': 'https://www.tnvacation.com/',
    'parks': 'https://tnstateparks.com/',
    'revenue': 'https://www.tn.gov/revenue.html',
    'sales_tax': 'https://www.tn.gov/revenue/taxes/sales-and-use-tax/due-dates-and-tax-rates.html',
    'tn_gov': 'https://www.tn.gov/',
    'smokies': 'https://www.nps.gov/grsm/',
    'tva': 'https://www.tva.com/',
}

STATE_LINKS = [
    ('Tennessee Driver Services &mdash; new residents', L['dl_new']),
    ('Register to vote in Tennessee', L['register']),
    ('Jobs4TN &mdash; state job board', L['jobs4tn']),
    ('Tennessee Department of Human Services &mdash; SNAP and family help', L['dhs']),
    ('TennCare &mdash; Tennessee Medicaid', L['tenncare']),
    ('TDOT SmartWay &mdash; road conditions and closures', L['smartway']),
    ('Tennessee State Parks', L['parks']),
    ('Tennessee Department of Tourist Development', L['travel']),
]

# ---------------------------------------------------------------- facts bar (scrolls under the header)
TICKER_FACTS = [
    'Tennessee became the 16th state on June 1, 1796 🎉',
    'Tennessee is the Volunteer State, a name earned by its volunteer soldiers in the War of 1812 🎖',
    'Tennessee borders eight states, tied with Missouri for the most 🗺',
    'Kuwohi, formerly Clingmans Dome, is the highest point in Tennessee at 6,643 feet 🏔',
    'Great Smoky Mountains National Park is the most visited national park in the United States 🌲',
    'Tennessee has 95 counties 🏛',
    'Knoxville was Tennessee\'s first capital; Nashville became the permanent capital in 1843 🏛',
    'The state is divided into three Grand Divisions: East, Middle and West Tennessee ⭐',
    'Reelfoot Lake was formed by the New Madrid earthquakes of 1811 and 1812 🌊',
    'The Grand Ole Opry first went on the air in Nashville in 1925 🎙',
    'Nashville is known around the world as Music City 🎸',
    'Memphis\'s Beale Street is called the Home of the Blues 🎷',
    'Elvis Presley made his first records at Sun Studio in Memphis 🎤',
    'Congress recognized Bristol as the Birthplace of Country Music in 1998 🪕',
    'Oak Ridge was built in secret during World War II for the Manhattan Project ⚛️',
    'The Tennessee Valley Authority was created in 1933 ⚡',
    'Three U.S. presidents called Tennessee home: Andrew Jackson, James K. Polk and Andrew Johnson 🇺🇸',
    'Tennessee\'s vote in 1920 was the 36th state ratification the 19th Amendment needed 🗳',
    'Tennessee does not tax wages or salaries 💰',
    'The mockingbird is Tennessee\'s state bird 🐦',
    'The iris is Tennessee\'s cultivated state flower, and the passion flower is its state wildflower 🌸',
    'The tulip poplar is Tennessee\'s state tree 🌳',
    'The raccoon is Tennessee\'s state wild animal 🦝',
    'The Tennessee Walking Horse is the state horse 🐎',
    'The firefly and the ladybug are Tennessee\'s state insects 🐞',
    'Limestone is Tennessee\'s state rock 🪨',
    'The Tennessee River pearl is the state gem 🦪',
    'Synchronous fireflies flash in unison for about two weeks each late spring in the Great Smoky Mountains ✨',
    'Fall Creek Falls drops 256 feet, one of the highest waterfalls in the eastern United States 💧',
    'Jonesborough, founded in 1779, is the oldest town in Tennessee 🏘',
    'Davy Crockett was born in what is now Greene County, Tennessee 🧭',
    'Dolly Parton grew up in Sevier County, home of Dollywood 🎡',
    'Lookout Mountain above Chattanooga was the site of the Civil War\'s Battle Above the Clouds ⛰',
    'The Tennessee River crosses the state twice: south through East Tennessee and north through West Tennessee 🏞',
    'Rocky Top is one of Tennessee\'s official state songs 🎶',
    'Tennessee\'s lowest point is on the Mississippi River in Shelby County, at 178 feet 📉',
]

# ---------------------------------------------------------------- extra detail for larger towns
# Attractions only where the official site is known; the link check drops links that stop working.
CUSTOM = {
    'Nashville': {
        'tagline': 'Music City, Tennessee\'s capital and its largest city',
        'employers': 'Vanderbilt University and Vanderbilt University Medical Center, HCA Healthcare, the State of Tennessee, Metro Nashville government, Asurion',
        'attractions': [
            ('Grand Ole Opry', 'https://www.opry.com/', 'The live country music radio show that has run since 1925, now at the Opry House'),
            ('Ryman Auditorium', 'https://www.ryman.com/', 'The Mother Church of Country Music downtown, home of the Opry for three decades'),
            ('Country Music Hall of Fame and Museum', 'https://www.countrymusichalloffame.org/', 'Exhibits, instruments and costumes from a century of country music'),
            ('The Parthenon', 'https://www.nashvilleparthenon.com/', 'A full-scale replica of the Athens Parthenon in Centennial Park, with an art museum inside'),
            ('The Hermitage', 'https://thehermitage.com/', 'President Andrew Jackson\'s home and plantation, with tours that include the people he enslaved'),
        ],
    },
    'Memphis': {
        'tagline': 'Home of the blues and birthplace of rock and roll, on the Mississippi River',
        'employers': 'FedEx, St. Jude Children\'s Research Hospital, Methodist Le Bonheur Healthcare, Memphis-Shelby County Schools, AutoZone',
        'attractions': [
            ('Graceland', 'https://www.graceland.com/', 'Elvis Presley\'s mansion, cars, planes and an entertainment complex'),
            ('National Civil Rights Museum', 'https://www.civilrightsmuseum.org/', 'Built around the Lorraine Motel, where Dr. Martin Luther King Jr. was assassinated'),
            ('Beale Street', 'https://www.bealestreet.com/', 'Three blocks of blues clubs, restaurants and neon downtown'),
            ('Sun Studio', 'https://www.sunstudio.com/', 'The small studio where Elvis, Johnny Cash and Jerry Lee Lewis first recorded'),
            ('Shelby Farms Park', 'https://www.shelbyfarmspark.org/', 'One of the largest urban parks in the country, with lakes, trails and bison'),
        ],
    },
    'Knoxville': {
        'tagline': 'Home of the University of Tennessee and the gateway to the Smokies',
        'employers': 'The University of Tennessee, Covenant Health, the University of Tennessee Medical Center, Knox County Schools, Pilot Company',
        'attractions': [
            ('Market Square', None, 'Downtown\'s 1850s square of restaurants, shops, a farmers market and outdoor concerts'),
            ('World\'s Fair Park and the Sunsphere', None, 'Lawns, fountains and the gold-glass tower left from the 1982 World\'s Fair'),
            ('Zoo Knoxville', 'https://www.zooknoxville.org/', 'A large zoo known for its red pandas and reptile center'),
            ('Ijams Nature Center', 'https://www.ijams.org/', 'Trails, quarry lakes and climbing in a 300-acre urban wilderness'),
            ('Knoxville Museum of Art', 'https://www.knoxart.org/', 'Free museum focused on the art of East Tennessee'),
        ],
    },
    'Chattanooga': {
        'tagline': 'The Scenic City on the Tennessee River, below Lookout Mountain',
        'employers': 'BlueCross BlueShield of Tennessee, Erlanger Health, Unum, Volkswagen Chattanooga, Hamilton County Schools',
        'attractions': [
            ('Tennessee Aquarium', 'https://www.tnaqua.org/', 'Freshwater and ocean buildings on the downtown riverfront'),
            ('Ruby Falls', 'https://www.rubyfalls.com/', 'An underground waterfall deep inside Lookout Mountain'),
            ('Lookout Mountain Incline Railway', 'https://www.ridetheincline.com/', 'A steep railway up the side of Lookout Mountain'),
            ('Walnut Street Bridge', None, 'One of the longest pedestrian bridges in the world, linking downtown and the North Shore'),
            ('Hunter Museum of American Art', 'https://www.huntermuseum.org/', 'American art on a bluff above the river'),
        ],
    },
    'Clarksville': {
        'tagline': 'A fast-growing river city next to Fort Campbell',
        'employers': 'Fort Campbell, Austin Peay State University, Clarksville-Montgomery County Schools, LG Electronics, Hankook Tire',
        'attractions': [
            ('Dunbar Cave State Park', 'https://tnstateparks.com/parks/dunbar-cave', 'Cave tours, a lake and trails inside the city'),
            ('Customs House Museum and Cultural Center', 'https://www.customshousemuseum.org/', 'Art, history and a model train layout in an 1898 post office'),
            ('Clarksville RiverWalk', None, 'A trail and park along the Cumberland River downtown'),
        ],
    },
    'Murfreesboro': {
        'tagline': 'The Rutherford County seat, near the geographic center of Tennessee',
        'employers': 'Middle Tennessee State University, Rutherford County Schools, Ascension Saint Thomas Rutherford, the Alvin C. York VA Medical Center',
        'attractions': [
            ('Stones River National Battlefield', 'https://www.nps.gov/stri/', 'Site of one of the bloodiest battles of the Civil War, with a visitor center and trails'),
            ('Cannonsburgh Village', None, 'A collection of restored pioneer-era buildings near downtown'),
            ('Discovery Center at Murfree Spring', None, 'A children\'s museum and wetlands'),
        ],
    },
    'Franklin': {
        'tagline': 'A historic Main Street town in Williamson County, south of Nashville',
        'employers': 'Nissan North America, Community Health Systems, Mars Petcare, Williamson Health, Williamson County Schools',
        'attractions': [
            ('Carter House and Carnton', 'https://boft.org/', 'Battle of Franklin sites run by the Battle of Franklin Trust'),
            ('Historic Downtown Franklin', None, 'A 16-block National Register district of shops and restaurants along Main Street'),
            ('Harlinsdale Farm Park', None, 'A former Tennessee Walking Horse farm turned city park'),
        ],
    },
    'Johnson City': {
        'tagline': 'The largest of the Tri-Cities and home of East Tennessee State University',
        'employers': 'Ballad Health, East Tennessee State University, the James H. Quillen VA Medical Center, Johnson City Schools',
        'attractions': [
            ('Gray Fossil Site and Museum', 'https://www.etsu.edu/gray-fossil-site-museum/', 'An active dig with fossils of red pandas, rhinos and mastodons, just north of town'),
            ('Tipton-Haynes State Historic Site', None, 'Historic buildings and a cave tied to the State of Franklin era'),
            ('Tweetsie Trail', None, 'A rail trail between Johnson City and Elizabethton'),
        ],
    },
    'Jackson': {
        'tagline': 'The hub of West Tennessee, midway between Memphis and Nashville',
        'employers': 'West Tennessee Healthcare, Jackson-Madison County Schools, Union University, manufacturers along Interstate 40',
        'attractions': [
            ('Casey Jones Village', 'https://www.caseyjones.com/', 'The home of the famous railroad engineer, a museum and an old country store'),
            ('Pinson Mounds State Archaeological Park', 'https://tnstateparks.com/parks/pinson-mounds', 'Native American mounds about 2,000 years old, south of the city'),
        ],
    },
    'Kingsport': {
        'tagline': 'A planned industrial city on the Holston River in the Tri-Cities',
        'employers': 'Eastman Chemical Company, Ballad Health, Kingsport City Schools',
        'attractions': [
            ('Bays Mountain Park', 'https://www.baysmountain.com/', 'A 3,550-acre nature preserve with a planetarium, wolves and trails'),
            ('Warriors\' Path State Park', 'https://tnstateparks.com/parks/warriors-path', 'Fort Patrick Henry Lake, golf, mountain biking and a children\'s farm'),
            ('Kingsport Carousel', None, 'A hand-carved carousel built by local volunteers downtown'),
        ],
    },
    'Bristol': {
        'tagline': 'The Birthplace of Country Music, shared with Virginia along State Street',
        'employers': 'Ballad Health, Bristol Motor Speedway, Bristol Tennessee City Schools, manufacturers',
        'attractions': [
            ('Birthplace of Country Music Museum', 'https://www.birthplaceofcountrymusic.org/', 'The story of the 1927 Bristol Sessions, a Smithsonian affiliate'),
            ('Bristol Motor Speedway', 'https://www.bristolmotorspeedway.com/', 'The steep half-mile NASCAR track known as the Last Great Colosseum'),
            ('State Street', None, 'Downtown\'s main street, with Tennessee on one side and Virginia on the other'),
        ],
    },
    'Oak Ridge': {
        'tagline': 'The Secret City of the Manhattan Project',
        'employers': 'Oak Ridge National Laboratory, the Y-12 National Security Complex, Methodist Medical Center, Oak Ridge Schools',
        'attractions': [
            ('American Museum of Science and Energy', 'https://amse.org/', 'Exhibits on the Manhattan Project and the science done in Oak Ridge'),
            ('Manhattan Project National Historical Park', 'https://www.nps.gov/mapr/', 'Bus tours of the wartime sites, run with the Department of Energy'),
            ('Melton Hill Lake', None, 'A reservoir used for rowing races and paddling'),
        ],
    },
    'Gatlinburg': {
        'tagline': 'A mountain resort town at the main entrance to the Great Smoky Mountains',
        'attractions': [
            ('Great Smoky Mountains National Park', 'https://www.nps.gov/grsm/', 'Newfound Gap Road, Cades Cove and hundreds of miles of trails start minutes from town'),
            ('Roaring Fork Motor Nature Trail', None, 'A narrow one-way drive past old homesteads, streams and waterfalls'),
            ('Gatlinburg Arts and Crafts Community', None, 'An 8-mile loop of artisan studios and shops'),
        ],
    },
    'Pigeon Forge': {
        'tagline': 'Home of Dollywood, between Sevierville and the Smokies',
        'attractions': [
            ('Dollywood', 'https://www.dollywood.com/', 'Dolly Parton\'s theme park, with coasters, mountain crafts and music'),
            ('The Island in Pigeon Forge', None, 'Shops, restaurants and a big observation wheel along the Parkway'),
            ('Old Mill', None, 'A working 1830 gristmill on the Little Pigeon River'),
        ],
    },
    'Sevierville': {
        'tagline': 'The Sevier County seat and Dolly Parton\'s hometown',
        'attractions': [
            ('Sevier County Courthouse', None, 'An 1896 courthouse with a statue of Dolly Parton on its lawn'),
            ('Forbidden Caverns', None, 'Cave tours in the foothills east of town'),
        ],
    },
    'Lynchburg': {
        'tagline': 'Home of the Jack Daniel Distillery, in tiny Moore County',
        'attractions': [
            ('Jack Daniel Distillery', 'https://www.jackdaniels.com/', 'Distillery tours and tastings in the hollow where Jack Daniel\'s is made'),
            ('Lynchburg Town Square', None, 'Shops around the 1885 Moore County Courthouse'),
        ],
    },
    'Greeneville': {
        'tagline': 'One of Tennessee\'s oldest towns and President Andrew Johnson\'s hometown',
        'attractions': [
            ('Andrew Johnson National Historic Site', 'https://www.nps.gov/anjo/', 'Johnson\'s tailor shop, homes and grave'),
            ('David Crockett Birthplace State Park', 'https://tnstateparks.com/parks/david-crockett-birthplace', 'A replica cabin at the frontiersman\'s birthplace on the Nolichucky River in Limestone; closed since the September 2024 floods, so check for a reopening date'),
        ],
    },
    'Columbia': {
        'tagline': 'The Maury County seat, known for Mule Day and President Polk\'s home',
        'attractions': [
            ('James K. Polk Home and Museum', 'https://jameskpolk.com/', 'The only surviving home of the 11th president apart from the White House'),
            ('Mule Day', None, 'A spring festival and parade that has drawn crowds since the 1840s'),
        ],
    },
    'Cookeville': {
        'tagline': 'Hub of the Upper Cumberland and home of Tennessee Tech',
        'employers': 'Cookeville Regional Medical Center, Tennessee Technological University, Putnam County Schools, manufacturers',
        'attractions': [
            ('Burgess Falls State Park', 'https://tnstateparks.com/parks/burgess-falls', 'A waterfall that drops more than 130 feet on the Falling Water River south of town'),
            ('Cummins Falls State Park', 'https://tnstateparks.com/parks/cummins-falls', 'A 75-foot waterfall and swimming hole north of town'),
            ('Cookeville Depot Museum', None, 'Railroad history in a 1909 depot downtown'),
        ],
    },
    'Hendersonville': {
        'tagline': 'A lakeside city on Old Hickory Lake, northeast of Nashville',
        'attractions': [
            ('Historic Rock Castle', None, 'A late-1700s stone house, one of the oldest buildings in Middle Tennessee'),
            ('Old Hickory Lake', None, 'Marinas, parks and boat ramps along the city\'s waterfront'),
        ],
    },
    'Cleveland': {'tagline': 'The Bradley County seat, between Chattanooga and the Ocoee River'},
    'Dayton': {
        'tagline': 'Site of the Scopes trial, on the Tennessee River',
        'attractions': [
            ('Rhea County Courthouse', None, 'The 1891 courthouse where the 1925 Scopes trial was held, with a museum downstairs'),
        ],
    },
}
