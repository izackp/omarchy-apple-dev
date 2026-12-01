//
//  LocalImage+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData
import PhotoDayShared

public typealias LocalImageCoreDataPropertiesSet = NSSet

extension LocalImage {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<LocalImage> {
        return NSFetchRequest<LocalImage>(entityName: "LocalImage")
    }

    @NSManaged public var filePath: String?
    @NSManaged public var fileSize: Int64
    @NSManaged public var isDirty: Bool
    @NSManaged public var lastUploadError: String?
    @NSManaged public var markedForDeletion: Bool
    @NSManaged public var modifiedAt: Date?
    @NSManaged public var moved: Bool
    @NSManaged public var needsUpload: Bool
    @NSManaged public var onlineUrl: String?
    @NSManaged public var thumbnail: Data?
    @NSManaged public var uploadTries: Int32
    @NSManaged public var subject: Subject?

}

extension LocalImage : Identifiable {

}
