from conans import ConanFile, CMake, tools
import os

class GoogleCloudCPPConan(ConanFile):
    name = "google_cloud_cpp"
    version = "0.21.1"
    upstream_version = "0.21.0"
    url = "https://github.com/googleapis/google-cloud-cpp"
    homepage = "https://github.com/googleapis/google-cloud-cpp"
    settings = "os", "compiler", "build_type", "arch"
    generators = (
        "cmake",
        "cmake_paths"
    )
    license = "BSD"
    description = "Google Cloud Client Library for C++"
    requires = ()
    exports = ["CMakeLists.txt"]
    options = {"fPIC": [True, False]}
    default_options = {"fPIC": False}

    _build_subfolder = "build_subfolder"

    def requirements(self):
        self.requires.add("google_cloud_cpp_common/0.25.1@{}/{}".format(self.user, self.channel))

    def source(self):
        self.run("git clone git@github.vaticlabs.net:anthony/google-cloud-cpp.git")
        self.run("cd google-cloud-cpp && git checkout v{} && cd ..".format(self.upstream_version))
        cmake_path = os.path.join("google-cloud-cpp", "CMakeLists.txt")
        tools.replace_in_file(cmake_path, "add_subdirectory(google/cloud/examples)", "")

        cmake_path = os.path.join("google-cloud-cpp", "google", "cloud", "storage",  "CMakeLists.txt")
        tools.replace_in_file(cmake_path, "add_subdirectory(examples)", "")
        tools.replace_in_file(cmake_path, "add_subdirectory(benchmarks)", "")

        cmake_path = os.path.join("google-cloud-cpp", "google", "cloud", "bigtable",  "CMakeLists.txt")
        tools.replace_in_file(cmake_path, "add_subdirectory(examples)", "")
        tools.replace_in_file(cmake_path, "add_subdirectory(benchmarks)", "")


    # https://docs.conan.io/en/latest/howtos/cmake_install.html#reuse-cmake-install
    def _configure_cmake(self):
        cmake = CMake(self)
        if self.options["fPIC"]:
            cmake.definitions["CMAKE_POSITION_INDEPENDENT_CODE"] = True
        cmake.definitions["GOOGLE_CLOUD_CPP_ENABLE_STORAGE"] = True
        cmake.definitions["BUILD_TESTING"] = False
        cmake.configure()
        return cmake

    def build(self):
        cmake = self._configure_cmake()
        cmake.build(target="storage_client")

    def package(self):
        cmake = self._configure_cmake()
        cmake.install()

    def package_info(self):
        self.cpp_info.libs = ["storage_client"]
