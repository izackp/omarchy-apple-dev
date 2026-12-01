//
//  CDMovedImage+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias CDMovedImageCoreDataPropertiesSet = NSSet

extension CDMovedImage {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<CDMovedImage> {
        return NSFetchRequest<CDMovedImage>(entityName: "MovedImage")
    }

    @NSManaged public var filePath: String?
    @NSManaged public var jobId: String?
    @NSManaged public var lastUploadError: String?
    @NSManaged public var sourceSubjectId: String?
    @NSManaged public var targetSubjectId: String?
    @NSManaged public var url: String?
    @NSManaged public var job: JobCapture?
    @NSManaged public var subject: CDSubject?

}

extension CDMovedImage : Identifiable {

}
