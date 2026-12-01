//
//  CDLocalImage+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias CDLocalImageCoreDataPropertiesSet = NSSet

extension CDLocalImage {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<CDLocalImage> {
        return NSFetchRequest<CDLocalImage>(entityName: "LocalImage")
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
    @NSManaged public var subject: CDSubject?

}

extension CDLocalImage : Identifiable {

}
