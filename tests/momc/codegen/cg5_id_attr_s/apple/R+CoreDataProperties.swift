//
//  R+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias RCoreDataPropertiesSet = NSSet

extension R {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<R> {
        return NSFetchRequest<R>(entityName: "R")
    }

    @NSManaged public var ID: String?

}

extension R : Identifiable {

}
