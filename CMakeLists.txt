cmake_minimum_required(VERSION 3.20)
project(yurotswar760 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 98)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

set(SOURCE_DIR "${CMAKE_CURRENT_SOURCE_DIR}/World War Source/devcpp/obj")

set(YUR_DEFINITIONS
    EXCEPTION_TRACER
    TLM_BUY_SELL
    TLM_SERVER_SAVE
    TLM_HOUSE_SYSTEM
    BDB_UTEVO_LUX
    BD_HOUSE_WINDOW
    TR_ANTI_AFK
    ELEM_VIP_LIST
    TR_SUMMONS
    TRS_GM_INVISIBLE
    TLM_SKULLS_PARTY
    BRN_EXIVA
    SD_BURST_ARROW
    BDB_REPLACE_SPEARS
    BD_ITEM_LOOK
    SM_RELOAD_CONFIG
    JD_DEATH_LIST
    CT_EXANI_TERA
    CVS_DAY_CYCLE
    TJ_MONSTER_BLOOD
    JD_WANDS
    __DEBUG_PLAYERS__
    YUR_CVS_MODS
    YUR_ICE_RAPIER
    YUR_AOL
    YUR_LOGIN_QUEUE
    YUR_MULTIPLIERS
    YUR_BOH
    YUR_NPC_EXT
    YUR_GUILD_SYSTEM
    YUR_CMD_EXT
    YUR_ITEM_EXT
    YUR_ACT_EXT
    YUR_NO_MONSTER_HEAL
    YUR_PVP_ARENA
    YUR_RINGS_AMULETS
    YUR_CONFIG_CAP
    YUR_FIGHT_MODE
    YUR_READABLES
    YUR_LEARN_SPELLS
    YUR_HEAL_EXHAUST
    YUR_SHUTDOWN
    YUR_ROOKGARD
    YUR_LIGHT_ITEM
    YUR_CLEAN_MAP
    YUR_GM_LOOK
    YUR_HIGH_LEVELS
    YUR_PREMIUM_PROMOTION
    YUR_INVISIBLE
    YUR_DRAINS
    YUR_BUILTIN_AAC
    TDS_BOX
    VITOR_RVR_HANDLING
    MOVE_UP
    _REX_FIGHT_MOD_
    BD_FOLLOW
)

# WOLV_LOAD_NPC is intentionally omitted: YurOTS War 760 has zero NPCs.

set(SOURCES
    creature.cpp database.cpp exception.cpp fileloader.cpp game.cpp guilds.cpp houses.cpp
    ioaccount.cpp ioaccountxml.cpp iomapbin.cpp iomapotbm.cpp iomapxml.cpp ioplayer.cpp
    ioplayerxml.cpp item.cpp itemloader.cpp items.cpp logger.cpp loginqueue.cpp luascript.cpp
    magic.cpp map.cpp md5.cpp mdump.cpp monster.cpp monsters.cpp networkmessage.cpp npc.cpp
    otserv.cpp player.cpp position.cpp protocol.cpp protocol76.cpp pvparena.cpp readables.cpp
    scheduler.cpp spawn.cpp spells.cpp status.cpp summons.cpp thing.cpp tile.cpp tools.cpp
    account.cpp actions.cpp allocator.cpp chat.cpp commands.cpp container.cpp
)

list(TRANSFORM SOURCES PREPEND "${SOURCE_DIR}/")

add_executable(YurOTS ${SOURCES})
target_include_directories(YurOTS PRIVATE "${SOURCE_DIR}")
target_compile_definitions(YurOTS PRIVATE ${YUR_DEFINITIONS} WIN32 _WIN32)

if(MSVC)
    target_compile_options(YurOTS PRIVATE /W3 /EHsc /bigobj /D_CRT_SECURE_NO_WARNINGS)
    target_link_libraries(YurOTS PRIVATE wsock32 ws2_32 dbghelp)
else()
    # MinGW-w64 is the supported toolchain: this legacy C++98 code needs no MSVC rewrite.
    target_compile_options(YurOTS PRIVATE -O2 -Wno-deprecated-declarations)
    target_link_libraries(YurOTS PRIVATE wsock32 ws2_32 dbghelp)

    find_package(PkgConfig REQUIRED)
    pkg_check_modules(LUA REQUIRED lua-5.1)
    pkg_check_modules(LIBXML2 REQUIRED libxml-2.0)
    pkg_check_modules(ZLIB_PC REQUIRED zlib)

    target_include_directories(YurOTS PRIVATE ${LUA_INCLUDE_DIRS} ${LIBXML2_INCLUDE_DIRS} ${ZLIB_PC_INCLUDE_DIRS})
    target_link_directories(YurOTS PRIVATE ${LUA_LIBRARY_DIRS} ${LIBXML2_LIBRARY_DIRS} ${ZLIB_PC_LIBRARY_DIRS})
    target_link_libraries(YurOTS PRIVATE ${LUA_LIBRARIES} ${LIBXML2_LIBRARIES} ${ZLIB_PC_LIBRARIES})
endif()
